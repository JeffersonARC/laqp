#!/usr/bin/env python3
"""
Louisiana QSO Party - Generate Final Report PDF

Generates PDF final report with leaderboards for a contest year.
Saves to data/results/final_report_{year}.pdf
"""

import sys
from pathlib import Path
from datetime import datetime

# xhtml2pdf
try:
    from xhtml2pdf import pisa
except ImportError:
    print("Error: xhtml2pdf is not installed. Please install it with: pip install xhtml2pdf")
    sys.exit(1)

# Add project to path
sys.path.insert(0, str(Path(__file__).parent))

from leaderboards import generate_leaderboards
from config.config import FINAL_REPORTS_DIR, LEADERBOARDS, RANKINGS
from generate_final_report import _create_html_document


def generate_final_report_pdf(year: str, output_dir: str = FINAL_REPORTS_DIR):
    """
    Generate final report PDF for a year.
    
    Args:
        year: Contest year
        output_dir: Directory to save PDF file
    """
    print("=" * 60)
    print(f"Louisiana QSO Party - Generate Final Report PDF ({year})")
    print("=" * 60)
    print()
    
    # Ensure output directory exists
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Generate leaderboards (don't save rankings again)
    print("Generating leaderboards...")
    sections = generate_leaderboards(year, LEADERBOARDS, RANKINGS, save_rankings=False)
    
    # Generate HTML string
    print("Creating HTML content...")
    html_content = _create_html_document(year, sections)
    
    # Define output file path
    output_file = output_path / f"final_report_{year}.pdf"
    
    print("Generating PDF...")
    # Generate PDF using xhtml2pdf
    with open(output_file, "w+b") as result_file:
        pisa_status = pisa.CreatePDF(html_content, dest=result_file)
        if pisa_status.err:
            print(f"Error generating PDF: {pisa_status.err}")
    
    # Summary
    total_tables = sum(len(section['tables']) for section in sections)
    total_entries = sum(
        len(table['rows']) 
        for section in sections 
        for table in section['tables']
    )
    
    print()
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    print(f"Sections: {len(sections)}")
    print(f"Tables: {total_tables}")
    print(f"Total entries: {total_entries}")
    print(f"Saved to: {output_file}")
    print()


if __name__ == "__main__":
    from config.config import CONTEST_YEAR
    
    # Get year from environment or command line
    if len(sys.argv) > 1:
        year = sys.argv[1]
    else:
        year = CONTEST_YEAR
    
    generate_final_report_pdf(year, FINAL_REPORTS_DIR)

