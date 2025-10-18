# Web to PDF Converter

This script converts a web page to a PDF document.

## Prerequisites

- Python 3
- `pip` (Python package installer)

## Installation

1.  **Install the `pdfkit` Python library:**

    ```bash
    pip install pdfkit
    ```

2.  **Install `wkhtmltopdf`:**

    `pdfkit` is a wrapper for `wkhtmltopdf`. You need to install `wkhtmltopdf` on your system.

    -   **Debian/Ubuntu:**
        ```bash
        sudo apt-get update
        sudo apt-get install wkhtmltopdf
        ```

    -   **macOS (using Homebrew):**
        ```bash
        brew install wkhtmltopdf
        ```

    -   **Windows:**
        Download the installer from the [wkhtmltopdf website](https://wkhtmltopdf.org/downloads.html) and install it. Make sure to add the installation directory to your system's `PATH`.

## Usage

You can run the script from your terminal.

```bash
python web_to_pdf.py <URL> <output_path.pdf>
```

### Example

```bash
python web_to_pdf.py https://www.google.com google.pdf
```

This will save the Google homepage as a PDF file named `google.pdf` in the current directory.
