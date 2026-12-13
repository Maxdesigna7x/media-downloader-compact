from concurrent.futures import ThreadPoolExecutor
from PySide6.QtCore import QSettings, QByteArray, QDate
from PySide6.QtWidgets import QMainWindow
from .tab import Tab
from .donation_prompt import DonationPrompt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.settings = QSettings()
        self.executor = ThreadPoolExecutor()
        self.setWindowTitle("Media Downloader")
        self.setup_panel()
        self.resize(720,390)
        self.read_settings()

    def read_settings(self):
        geometry = self.settings.value("compact_geometry", QByteArray())
        if not geometry.isEmpty():
            self.restoreGeometry(geometry)
    

    def write_settings(self):
        self.settings.setValue("compact_geometry", self.saveGeometry())
        current_tab = self.panel
        self.settings.setValue("download_dir", current_tab.directory_picker.path)
        self.settings.setValue("include_id_in_filename", current_tab.ui.includeIdInFilenameCheckBox.isChecked())
        self.settings.setValue("embed_subtitles", current_tab.ui.embedSubtitlesCheckBox.isChecked())
        self.settings.setValue("crop_thumbnails", current_tab.ui.cropThumbnailsCheckBox.isChecked())

        _format = current_tab.ui.formatComboBox.currentText()
        self.settings.setValue("format", _format)

        if subtitle_lang := current_tab.ui.subtitlesComboBox.currentData():
            self.settings.setValue("subtitle_lang", subtitle_lang)
            
        if current_tab.preferred_quality_selected:
            match _format:
                case "Video":
                    self.settings.setValue("video_quality", current_tab.ui.qualityComboBox.currentData())
                case "Audio":
                    self.settings.setValue("audio_quality", current_tab.ui.qualityComboBox.currentData())

        current_date = QDate.currentDate()
        first_opened = self.settings.value("first_opened", type=QDate)
        if not first_opened or not first_opened.isValid():
            first_opened = current_date
            self.settings.setValue("first_opened", first_opened)

        open_count = self.settings.value("open_count", 0, type=int) + 1
        if open_count <= 5:
            self.settings.setValue("open_count", open_count)
        elif (
            current_date.month() == 12
            and first_opened.daysTo(current_date) > 13
            and self.settings.value("donation_prompt_shown_in", -1, type=int) != current_date.year()
        ):
            DonationPrompt(self).exec()
            self.settings.setValue("donation_prompt_shown_in", current_date.year())


    def closeEvent(self, event):
        self.panel.destroy()
        self.executor.shutdown(wait=False)
        self.write_settings()
        event.accept()

    def setup_panel(self):
        download_dir = self.settings.value("download_dir")
        include_id_in_filename = self.settings.value("include_id_in_filename", True, type=bool)
        embed_subtitles = self.settings.value("embed_subtitles", True, type=bool)
        crop_thumbnails = self.settings.value("crop_thumbnails", False, type=bool)
        _format = self.settings.value("format", "Video")
        quality = None

        if quality is None:
            match _format:
                case "Video":
                    quality = self.settings.value("video_quality", 1440, type=int)
                case "Audio":
                    quality = self.settings.value("audio_quality", 0, type=int)

        new_tab = Tab(self, download_dir, _format)
        new_tab.ui.includeIdInFilenameCheckBox.setChecked(include_id_in_filename)
        new_tab.ui.embedSubtitlesCheckBox.setChecked(embed_subtitles)
        new_tab.ui.cropThumbnailsCheckBox.setChecked(crop_thumbnails)
        new_tab.ui.formatComboBox.setCurrentText(_format)
        new_tab.ui.qualityComboBox.setCurrentIndex(
            new_tab.ui.qualityComboBox.findData(quality)
        )

        self.panel = new_tab
        self.setCentralWidget(self.panel)
