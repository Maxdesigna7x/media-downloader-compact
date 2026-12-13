# Media Downloader Compact

Versión compacta de [Media Downloader 6.0.2 de Marko Pejić](https://github.com/markop404/media-downloader/tree/a6e1c7afff28232f7420225e3e8ac8946c422d38) para Arch Linux. Reúne los enlaces y los ajustes de descarga en una ventana oscura de 720 × 390 píxeles, sin pestañas. El progreso aparece junto a los botones durante la descarga.

![Ventana de Media Downloader Compact](resources/screenshots/compact.png)

## Instalación en Arch Linux

Necesitas Python, Git y FFmpeg. Desde la raíz del repositorio, ejecuta lo siguiente para instalar la aplicación en un entorno virtual y crear el acceso en el menú de tu usuario.

```bash
bash install.sh
```

Busca **Media Downloader** en el menú. Si ya estaba abierto, ciérralo y vuelve a iniciarlo. Esta edición utiliza el mismo identificador de escritorio que la aplicación de Marko Pejić.

## Uso

Pega un enlace por línea, elige audio o video y selecciona la carpeta de destino. Usa **Load Options** para consultar las calidades y los subtítulos disponibles. Pulsa **Download** para empezar.

## Créditos y licencia

La interfaz utiliza PySide6 y el motor de descarga es [yt-dlp](https://github.com/yt-dlp/yt-dlp). Esta edición modifica la presentación, el icono y la navegación del proyecto original. Consulta la [documentación original](UPSTREAM.md) y la [licencia GNU GPL v3](COPYING). Los paquetes enlazados en la documentación original corresponden al proyecto de origen.
