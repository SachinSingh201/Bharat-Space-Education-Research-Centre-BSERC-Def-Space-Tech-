# How to Upload and Share Your Google Notebook
**Bharat Space Education Research Centre (BSERC) – Week 1 Project 1**

---

## Option A: Google NotebookLM / Gemini Notebook (Official Project Platform)
This is the designated platform for Week 1 Project 1.

### Step 1: Open Google NotebookLM
1. Open your browser and navigate to: **[notebook.google.com](https://notebook.google.com)**.
2. Sign in with your Google account.

### Step 2: Create Notebook & Upload Pre-Formatted Sources
1. Click **+ New notebook** (or **Create new**).
2. Title your notebook:  
   `BSERC: Spacecraft Dynamics & Chandrayaan-3 Orbital Mechanics`
3. Generate the PDF sourcebooks locally if needed (`python generate_uploadable_notebooks.py`) and click **Upload Sources** (or **Add Sources**):
   - **Method 1 (Consolidated Master File):** Drag and drop:  
     `Week-1/Project-1_Source_Grounded_Notebook/BSERC_Spacecraft_Dynamics_Master_Sourcebook.pdf`
   - **Method 2 (Multi-Source Kit - Recommended):** Drag and drop all 6 individual PDFs from:  
     `Week-1/Project-1_Source_Grounded_Notebook/upload_ready_sources/` (or upload the `.md` files directly from `sources/`).
4. NotebookLM will parse and ingest the sources within 5–10 seconds.

### Step 3: Test Grounding & Generate Studio Panel Artifacts
1. **Chat Queries:**
   - In chat, ask: *"Explain the Chandrayaan-3 Earth-Bound Manoeuvres sequence and delta-v values."*
   - Verify that citations `[1]`, `[2]` appear next to claims and point to `SRC-02`.
2. **Off-Topic Guardrail Test:**
   - Ask: *"Give me a chocolate cake recipe."*
   - Confirm that the notebook refuses ungrounded answering.
3. **Studio Panel Generation:**
   - Click **Audio Overview** -> **Generate** (produces the dual-host deep dive audio).
   - Click **Study Guide** / **Briefing Doc**.
   - Click **Quiz** / **Flashcards**.
   - Direct the notebook: *"Summarize the core equations in Hindi"* to fulfill the mother-tongue requirement.

### Step 4: Generate Public Share Link (For BSERC Portal Submission)
1. At the top right of your notebook, click the **Share** button.
2. Under General Access, change permissions to:  
   **"Anyone with the link can view"** (Viewer permission).
3. Click **Copy link**.
4. Test the link: Open a fresh **Incognito / Private window**, paste the link, and verify that the notebook opens cleanly without requiring editor permissions.
5. In the BSERC submission form ([ai.bserc.org/projects](https://ai.bserc.org/projects)), paste this link into **Section 8 (Demo / Video / Presentation link)**.

---

## Option B: Google Colab Notebook (`.ipynb`)
If you wish to share a computational Jupyter notebook running live Python code:

### Step 1: Open Google Colab
1. Navigate to: **[colab.research.google.com](https://colab.research.google.com)**.

### Step 2: Upload the Notebook File
1. In the dialogue, click the **Upload** tab.
2. Select or drag-and-drop:  
   `Week-1/Project-1_Source_Grounded_Notebook/BSERC_Spacecraft_Dynamics_Grounded_Notebook.ipynb`
3. The notebook will open with runnable Python cells, orbit trajectory plots (Matplotlib), and delta-v calculations.

### Step 3: Share Public Link
1. Click the **Share** button at the top right of Google Colab.
2. Under "General access", select **Anyone with the link** -> **Viewer**.
3. Click **Copy link**.

