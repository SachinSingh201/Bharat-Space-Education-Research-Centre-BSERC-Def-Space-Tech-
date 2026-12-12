#!/usr/bin/env python3
"""
Automated BSERC Submission Packager for Project 2: Thinking in HTML
Bharat Space Education Research Centre (BSERC)

Verifies that all required HTML files and prompts.md exist, enforces size quotas (<10 MB),
and creates a clean ZIP archive ready for upload to ai.bserc.org/projects.
"""

import os
import sys
import zipfile

def build_submission_zip(output_zip_name="Project2_Thinking_in_HTML.zip"):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    apps_dir = os.path.join(base_dir, "apps")
    prompts_file = os.path.join(base_dir, "prompts.md")
    index_file = os.path.join(base_dir, "index.html")

    required_apps = [
        "01_revision_dashboard.html",
        "02_money_explorer.html",
        "03_solar_orbit_model.html",
        "04_decision_helper.html",
        "05_interactive_deck.html"
    ]

    print("--- BSERC Project 2 Submission Validator ---")
    
    # 1. Check prompts.md
    if not os.path.exists(prompts_file):
        print(f"[ERROR] Missing required prompts file: {prompts_file}")
        return False
    print(f"✓ Found: prompts.md ({os.path.getsize(prompts_file)} bytes)")

    # 2. Check HTML files
    found_apps = []
    for app in required_apps:
        app_path = os.path.join(apps_dir, app)
        if os.path.exists(app_path):
            found_apps.append(app_path)
            print(f"✓ Found App: {app} ({os.path.getsize(app_path):,} bytes)")
        else:
            print(f"⚠ Missing App: {app}")

    if len(found_apps) < 3:
        print(f"[ERROR] Requirement specifies at least 3 HTML files. Found only {len(found_apps)}.")
        return False

    # 3. Create ZIP Archive
    output_zip_path = os.path.join(base_dir, output_zip_name)
    with zipfile.ZipFile(output_zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        # Add prompts.md
        zipf.write(prompts_file, arcname="prompts.md")
        # Add index.html
        if os.path.exists(index_file):
            zipf.write(index_file, arcname="index.html")
        # Add apps
        for app_path in found_apps:
            arcname = os.path.join("apps", os.path.basename(app_path))
            zipf.write(app_path, arcname=arcname)

    zip_size_bytes = os.path.getsize(output_zip_path)
    zip_size_mb = zip_size_bytes / (1024 * 1024)

    print("\n-------------------------------------------")
    print(f"✓ Successfully generated submission package: {output_zip_name}")
    print(f"✓ Location: {output_zip_path}")
    print(f"✓ Size: {zip_size_mb:.2f} MB ({zip_size_bytes:,} bytes)")
    
    if zip_size_mb > 10.0:
        print("[WARNING] ZIP archive exceeds the 10 MB limit specified on Page 6 of the PDF.")
        return False
    else:
        print("✓ Compliance: Package size is well under the 10 MB limit.")

    return True

if __name__ == "__main__":
    name_arg = sys.argv[1] if len(sys.argv) > 1 else "Project2_Thinking_in_HTML.zip"
    build_submission_zip(name_arg)

