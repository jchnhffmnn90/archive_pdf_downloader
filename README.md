# 📄 Archive PDF Downloader

A lightweight Python script to download web pages from archive services (like archive.is) and save them as high-quality PDFs using Playwright.

## ✨ Features

- 🚀 **Automated PDF Generation**: Uses Playwright (Chromium) for accurate rendering.
- 🧹 **Filename Sanitization**: Automatically cleans page titles for valid cross-platform filenames.
- 🕵️ **User-Agent Spoofing**: Mimics a modern browser to avoid basic bot detection.
- 🖼️ **Visible/Headless Modes**: Run silently in the background or watch the browser work.
- 📁 **Custom Output**: Specify your preferred download directory.

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/jchnhffmnn90/archive_pdf_downloader.git
   cd archive_pdf_downloader
   ```

2. **Install dependencies:**
   ```bash
   pip install playwright
   ```

3. **Install the browser binaries:**
   ```bash
   playwright install chromium
   ```

## 🚀 Usage

Run the script from your terminal:

```bash
python archive_pdf.py "https://archive.is/example-link"
```

### Options

| Flag | Description | Default |
|------|-------------|---------|
| `url` | The archive URL you want to download (Required) | - |
| `-o`, `--output` | Directory where the PDF will be saved | `downloads` |
| `--visible` | Run the browser in non-headless mode | `False` |

### Example

```bash
python archive_pdf.py "https://archive.is/..." --output ./my_articles --visible
```

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.
