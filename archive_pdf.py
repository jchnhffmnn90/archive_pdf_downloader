#!/usr/bin/env python3
"""Module to download the content of a given Link to an article."""
import os
import re
import argparse
import sys
import time

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("Error: Playwright is not installed. Please install it with 'pip install playwright' and run 'playwright install'.")
    sys.exit(1)


def sanitize_filename(title):
    """Cleans up the page title to create a valid filename."""
    clean = re.sub(r'[\\/*?:<>|]', "", title)
    return " ".join(clean.split()).strip()

def save_archive_to_pdf(url, output_folder, visible=False):
    """
    Navigates to an archive.is URL and saves the page as a PDF.
    """
    if not os.path.exists(output_folder):
        try:
            os.makedirs(output_folder)
        except OSError as e:
            print(f"❌ Error creating directory {output_folder}: {e}")
            sys.exit(1)
            
    print(f"🚀 Launching browser ({'Headless' if not visible else 'Visible'})...")
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not visible)

        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            viewport={'width': 1920, 'height': 1080}
        )
        page = context.new_page()
        print(f"🌍 Navigating to: {url}")

        try:
            page.goto(url, timeout=600000, wait_until="networkidle")

            try:
                page.wait_for_selector('div#Content', timeout=10000)
            except:
                print("⚠️  Warning: specific archive content identifier not found. Creating PDF anyway...")

            page_title = page.title()
            if not page_title or "archive" in page_title.lower():
                clean_name = "archive_export_" + str(int(time.time()))
            else:
                clean_name = sanitize_filename(page_title)
            
            clean_name = clean_name[:100]
            output_path = os.path.join(output_folder, f"{clean_name}.pdf")
            
            print(f"💾 Saving PDF to: {output_path}")
            page.pdf(path=output_path, format="A4")
            print("✅ Download complete!")


        except Exception as e:
            print(f"❌ Error during processing: {e}")
        finally:
            browser.close()


def main():
    parser = argparse.ArgumentParser(description="Download archive.is pages as PDF files.")
    parser.add_argument("url", help= "The archive.is URL to download.")
    parser.add_argument('-o', '--output', default="pdfs", help="Output folder (default: pdfs)")
    parser.add_argument('--visible', action='store_true', help="Run browser in visible mode (useful for solving CAPTCHAs manually)")
    args = parser. parse_args()
    save_archive_to_pdf(args.url, args.output, args.visible)

if __name__ == "__ main__":
    main()