import pdfkit
import argparse
import sys

def web_to_pdf(url, output_path):
    """
    Converts a web page to a PDF.

    Args:
        url: The URL of the web page to convert.
        output_path: The path to save the PDF file.
    """
    try:
        pdfkit.from_url(url, output_path)
        print(f"Successfully converted {url} to {output_path}")
    except Exception as e:
        print(f"An error occurred: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert a web page to a PDF.")
    parser.add_argument("url", help="The URL of the web page to convert.")
    parser.add_argument("output_path", help="The path to save the PDF file.")
    args = parser.parse_args()

    web_to_pdf(args.url, args.output_path)
