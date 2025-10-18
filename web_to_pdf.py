import pdfkit
import argparse
import sys
import os
from urllib.parse import urlparse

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
        print(f"An error occurred while converting {url}: {e}", file=sys.stderr)

def main():
    parser = argparse.ArgumentParser(description="Convert a list of web pages from a file to PDFs.")
    parser.add_argument("url_file", help="The path to a file containing a list of URLs to convert (one URL per line).")
    parser.add_argument("output_directory", help="The directory to save the PDF files.")
    args = parser.parse_args()

    if not os.path.exists(args.output_directory):
        os.makedirs(args.output_directory)

    with open(args.url_file, 'r') as f:
        for url in f:
            url = url.strip()
            if url:
                try:
                    # Generate a filename from the URL
                    parsed_url = urlparse(url)
                    # Use the last part of the path as the filename
                    filename = os.path.basename(parsed_url.path)
                    if not filename:
                        # If there's no path, use the netloc (domain name)
                        filename = parsed_url.netloc

                    # Ensure the filename has a .pdf extension
                    if not filename.endswith('.pdf'):
                        filename += ".pdf"

                    output_path = os.path.join(args.output_directory, filename)
                    web_to_pdf(url, output_path)
                except Exception as e:
                    print(f"An error occurred while processing {url}: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()
