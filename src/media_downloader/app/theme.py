from pathlib import Path
from PySide6.QtWidgets import QFrame,QGridLayout,QHBoxLayout,QVBoxLayout,QLabel,QSizePolicy,QComboBox
from PySide6.QtGui import QIcon,QPixmap,QPalette,QColor
from PySide6.QtCore import Qt,QSize
from .config import Config

paths={
'links':'M10 13a5 5 0 0 0 7 0l4-4a5 5 0 0 0-7-7l-2 2 M14 11a5 5 0 0 0-7 0l-4 4a5 5 0 0 0 7 7l2-2',
'settings':'M2 5h12m5 0h3M2 12h3m5 0h12M2 19h9m5 0h6 M14 5a2.5 2.5 0 1 0 5 0a2.5 2.5 0 1 0-5 0 M5 12a2.5 2.5 0 1 0 5 0a2.5 2.5 0 1 0-5 0 M11 19a2.5 2.5 0 1 0 5 0a2.5 2.5 0 1 0-5 0',
'down':'M12 2v14m-6-6 6 6 6-6M3 16v5h18v-5',
'plus':'M12 3v18M3 12h18',
'info':'M12 2a10 10 0 1 0 .01 0M12 11v6m0-10v.5',
'refresh':'M3 10a9 9 0 0 1 16-4l2 2m0-6v6h-6M21 14A9 9 0 0 1 5 18l-2-2m0 6v-6h6',
'check':'M3 12l6 6L21 6',
'warn':'M12 3L1 21h22ZM12 9v5m0 3v.3'}
def icon(name,color='#eeeeee'):
    p=QPixmap()
    p.loadFromData(f'<svg xmlns="http://www.w3.org/2000/svg" width="72" height="72" viewBox="0 0 24 24"><path d="{paths[name]}" fill="none" stroke="{color}" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round"/></svg>'.encode())
    return QIcon(p)

def style(app):
    from PySide6.QtCore import QDir
    QDir.setSearchPaths("assets", [str(Path(__file__).resolve().parents[1] / "assets")])
    app.setStyle('Fusion')
    app.styleHints().setColorScheme(Qt.ColorScheme.Dark)
    p=app.palette()
    for key,value in dict(Window='#141414',WindowText='#f1f1f1',Base='#151515',AlternateBase='#202020',Text='#f1f1f1',Button='#262626',ButtonText='#f1f1f1',Highlight='#225487',HighlightedText='#ffffff',Link='#75c5ff',PlaceholderText='#989898',ToolTipBase='#242424',ToolTipText='#f1f1f1').items():
        p.setColor(getattr(QPalette.ColorRole,key),QColor(value))
    app.setPalette(p)
    for k in Config.STATUS_LABEL_ICONS:
        Config.STATUS_LABEL_ICONS[k]=icon('check' if 'finished' in k else 'warn' if 'fail' in k or 'cancel' in k or k=='no_internet' else 'refresh' if k in ('pulling_data','extracting_urls') else 'down')
    app.setStyleSheet("""
    QWidget {font-family:"Adwaita Sans";font-size:14px}
    QComboBox::drop-down {border:0;width:32px}
    QComboBox::down-arrow {image:url(assets:/arrow.png);width:14px;height:14px}
    QCheckBox::indicator {border:1px solid #797979;border-radius:4px;background:#1b1b1b}
    QCheckBox::indicator:checked {background:#69baff;border-color:#69baff; image:url(assets:/check.png)}
    QCheckBox::indicator:disabled {background:#535353}
    QCheckBox::indicator:hover {border-color:#9ed5ff}
    QFrame#card {background:#1b1b1b; border:1px solid #353535; border-radius:4px}
    QLabel#heading {font-size:15px; font-weight:600}
    QPlainTextEdit,QComboBox,QLabel#downloadFolderIndicatorLabel {background:#151515; border:1px solid #414141; border-radius:4px; padding:3px 8px}
    QPlainTextEdit:focus,QComboBox:hover {border-color:#4085bd}
    QComboBox {min-height:20px; padding-right:22px}
    QComboBox QAbstractItemView {background:#222222; selection-background-color:#225487}
    QPushButton {background:#262626; border:1px solid #434343; border-radius:4px; padding:4px 12px; min-height:19px}
    QPushButton:hover {background:#353535}
    QPushButton#downloadButton {background:#215386; border-color:#346ca4}
    QPushButton#downloadButton:hover {background:#2b659e}
    QPushButton:pressed,QPushButton#downloadButton:pressed {background:#171717}
    QPushButton:disabled,QComboBox:disabled,QCheckBox:disabled {color:#888888}
    QCheckBox {spacing:10px; min-height:19px}
    QCheckBox::indicator {width:16px;height:16px}
    QProgressBar {background:#353535; border-radius:2px; min-height:4px;max-height:4px}
    QProgressBar::chunk {background:#64baff;border-radius:2px}
    QScrollBar:vertical {width:10px;background:#1e1e1e}
    QScrollBar::handle:vertical {background:#595959;border-radius:5px;min-height:20px}
    QScrollBar::add-line:vertical,QScrollBar::sub-line:vertical {height:0}
    """)
def arrange(u):
    root=u.verticalLayout
    def empty(layout):
        while layout.count():
            item=layout.takeAt(0)
            if item.layout():
                empty(item.layout())
    empty(root)
    root.setContentsMargins(10,10,10,10)
    root.setSpacing(8)
    def card(name,title,stretch=0):
        frame=QFrame()
        frame.setObjectName('card')
        root.addWidget(frame,stretch)
        box=QVBoxLayout(frame)
        box.setContentsMargins(12,9,12,10)
        box.setSpacing(6)
        row=QHBoxLayout()
        row.setSpacing(8)
        mark=QLabel()
        mark.setPixmap(icon(name,'#55aff5').pixmap(18,18))
        row.addWidget(mark)
        label=QLabel(title)
        label.setObjectName('heading')
        row.addWidget(label,1)
        box.addLayout(row)
        return box
    links=card('links','Links',1)
    u.urlEntry.setMinimumHeight(54)
    links.addWidget(u.urlEntry)
    opts=card('settings','Download settings')
    grid=QGridLayout()
    grid.setHorizontalSpacing(9)
    grid.setVerticalSpacing(6)
    grid.setColumnStretch(1,1)
    grid.setColumnStretch(4,1)
    grid.setColumnMinimumWidth(2,6)
    grid.setContentsMargins(0,1,0,2)
    for i,(label,combo) in enumerate([(u.formatLabel,u.formatComboBox),(u.qualityLabel,u.qualityComboBox),(u.subtitlesLabel,u.subtitlesComboBox),(u.downloadFolderLabel,None)]):
        col=(i%2)*3
        grid.addWidget(label,i//2,col,Qt.AlignRight|Qt.AlignVCenter)
        if combo:
            combo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
            combo.setMinimumContentsLength(7)
            grid.addWidget(combo,i//2,col+1)
    folder=QHBoxLayout()
    folder.setSpacing(10)
    u.downloadFolderIndicatorLabel.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Preferred)
    u.setDownloadFolderButton.setIcon(QIcon())
    folder.addWidget(u.downloadFolderIndicatorLabel,1)
    folder.addWidget(u.setDownloadFolderButton)
    grid.addLayout(folder,1,4)
    opts.addLayout(grid)
    for b in [u.includeIdInFilenameCheckBox,u.cropThumbnailsCheckBox,u.embedSubtitlesCheckBox]:
        line=QHBoxLayout()
        line.setContentsMargins(0,0,0,0)
        line.addWidget(b)
        line.addStretch()
        opts.addLayout(line)
    actions=QHBoxLayout()
    actions.setSpacing(12)
    u.statusIconLabel.setFixedSize(17,17)
    u.statusIconLabel.hide()
    actions.addWidget(u.statusIconLabel)
    actions.addWidget(u.statusLabel,1)
    u.percent=QLabel()
    actions.addWidget(u.percent)
    for b,n in [(u.dataPullButton,'refresh'),(u.downloadButton,'down')]:
        b.setIcon(icon(n))
        b.setIconSize(QSize(18,18))
        actions.addWidget(b)
    opts.addLayout(actions)
    u.progressBar.setTextVisible(False)
    u.progressBar.valueChanged.connect(lambda v:u.percent.setText(f'{v}%' if v>0 else ''))
    u.progressBar.hide()
    opts.addWidget(u.progressBar)
