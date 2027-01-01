# Bihar 10th PYQs - Question Paper Processing System

A Python pipeline for extracting, annotating, and organizing collected Bihar Board (BSEB) Class 10 previous-year question papers from 2011 to 2026. Coverage varies by subject; see the current coverage audit in `source_strategy.md`.

## 📊 Data Pipeline Overview

```mermaid
flowchart LR
    A[PDF Papers] -->|process_paper.py| B[Raw JSON]
    B -->|jev_annotate_subject.py| C[Jevified JSON]
    C -->|merge_*.py| D[Merged Pro Data]
    D -->|split_*_by_chapter.py| E[By Chapter]
    D -->|split_*_by_type.py| F[By Type]
    F -->|split_*_types_by_chapters.py| G[Type+Chapter]
```

---

## 📁 Folder Structure

| Folder | Contents |
|--------|----------|
| `{subject}_papers/` | Downloaded PDF question papers (2011-2026) |
| `{subject}_data/` | Raw extracted JSON (Questions extracted via Gemini) |
| `{subject}_data_jevified/` | High-accuracy JSON mapped to official BSEB chapters via TypeSafe AI Jev |
| `{subject}_pro/` | Merged master file: all years combined into one dictionary |
| `{subject}_pro_chapters/` | Data split by chapter (nested by section folders for multi-section subjects) |
| `{subject}_pro_types/` | Data split by question type (Objective, Short Answer, Long Answer, etc.) |
| `{subject}_pro_type_chapters/` | Categorized by type and then nested by section & chapter (with manifests) |

*(Note: Multi-section subjects like Social Science, Hindi, English, and Sanskrit nest their chapters cleanly into subdirectories by section/book: e.g. `History/`, `Geography/`, `Godhuli/`, `Varnika/`, `Panorama/`, `Panorama_Reader/`, `Piyusham/`, `Vyakaran/`).*


---

## 📚 Class 10 Subjects Covered

The pipeline supports the following subjects with complete Bihar Board chapter mappings:
- **Science** (NCERT - 16 Chapters)
- **Mathematics** (NCERT - 15 Chapters)
- **Social Science** (NCERT - 35 Chapters)
- **Hindi** (Godhuli Bhag 2, Varnika Bhag 2 - 54 Chapters)
- **English** (Panorama Part 2, Panorama English Reader - 43 Chapters)
- **Sanskrit** (Piyusham Bhag 2, Piyusham Drutpathay - 28 Chapters)

---

## 🛠️ Scripts & Usage

### 1. Extraction
- `process_{subject}_paper.py`: Core engines using Gemini 3.8/3.5/2.0 Flash to extract structured JSON from PDFs.
- `batch_processing_{subject}.py`: Automates parallel extraction for multiple years of a specific subject.

### 2. High-Accuracy Classification (Jevification)
- `jev_annotate_subject.py`: Uses TypeSafe AI's Jev model to map questions to specific NCERT/BSEB chapters with confidence scores.
- `run_jev_pipeline.py`: Master runner to classify all unclassified/newly added papers across all 6 subjects using 16 parallel workers.

### 3. Duplication Audit
- `all_pairs_overlap_audit.json`: Saved results from a previous cross-paper overlap audit. Its former generator (`scratch/all_pairs_audit.py`) is not included in this checkout, so the report cannot currently be regenerated here.

### 4. Processing & Organization
- `run_final_merge_split.py`: A unified master script that automatically executes all merges and splits sequentially.
- `pipeline_audit.py`: Checks paper coverage, processing, Jevification, merge, and nested split outputs.
- `merge_{subject}.py`: Combines all annual JSON files into a single master "Pro" file.
- `split_{subject}_by_chapter.py`: Splits the data into individual chapter files.
- `split_{subject}_by_type.py`: Groups questions into categories (e.g., Objective, Essay, Letter Writing).
- `split_{subject}_types_by_chapters.py`: Provides the most granular organization (e.g., "Short Answer" questions for "Real Numbers").

---

## ⚡ Parallel Processing & Robustness

All batch processing and annotation scripts support **parallel execution** with enhanced robustness features.

### Advanced Features:
- **Configurable Workers**: Supports up to 16 parallel workers for blazing fast Jev classification.
- **Smart Caching/Resume**: Jevification scripts automatically skip already classified files, processing only new/backlog items.
- **Safe State Management**: Atomic `threading.Lock` for clean, non-overlapping console logs.
- **Robust Error Handling**:
    - **Retry Logic**: Exponential backoff and pool rotation for handling 503/429 API errors.

---

## 🔧 Installation & Setup

```bash
pip install google-generativeai requests python-dotenv
```

### Environment Configuration
Copy `.env.example` to `.env` in the root directory and fill in your keys:

| Variable | Required for |
|----------|--------------|
| `TYPESAFE_API_KEY` | High-accuracy Jev chapter-classification pipeline (`jev_utils.py`) |
| `GOOGLE_API_KEY` | Gemini extraction/annotation in standalone mode (`utils.py`) |
| `AIza...` | Array of Gemini keys used by `gemini_pool.py` for rate-limit balancing |

> [!WARNING]
> Never hardcode API keys in source files. `.env` is gitignored — keep real keys there only.

> [!TIP]
> **API Architecture (Monorepo vs. Standalone)**
> This repository supports two modes of execution:
> 1. **Monorepo Mode**: If found inside the `gurukulam` monorepo (with `repo-management-tools` in the parent), it uses the centralized `gemini_pool.py`. This provides global concurrency control and shared rate-limiting across 10+ rotating API keys.
> 2. **Standalone Mode**: If cloned independently, it falls back to standard `google-generativeai` logic using the local `.env` key.

---

## 🚀 Getting Started

1. **Prepare PDFs**: Place PDFs in `{subject}_papers/`.
2. **Batch Extract**: Run `python batch_processing_{subject}.py` to extract raw data.
3. **Classify**: Run `python run_jev_pipeline.py` to map questions to chapters.
4. **Finalize**: Run `python run_final_merge_split.py` to generate the organized production data sets.

---

## 📝 Status
- ✅ Project Structure & Folder Schema Cleaned (6 Subjects)
- ✅ Current processed corpus: 151 paper files and 11,629 question records; subject coverage gaps are listed in `source_strategy.md`.
- ✅ Current manual-review and model-review queues are empty. English grouped questions have 160 individually classified child questions; 39 mixed-chapter parent containers remain unassigned at parent level.
- ✅ Saved question-match audit: all 11,629 source records match by file/index, ID, and raw question content.
- ✅ Merge and nested split datasets generated for all 6 subjects.
- ✅ Manual Review Web UI & Workflow (`manual_review.html` + `apply_manual_classifications.py`)

---

## 🖥️ Manual Review & Classification UI

For classifying remaining edge cases or unclassified questions:

1. **Option A (Zero-setup local server with continuous auto-save)**:
   ```bash
   python server_manual_review.py
   ```
   - Automatically loads questions directly in your browser (no drag-and-drop required).
   - Automatically saves every classification directly into `manual_classifications.json` in the project folder continuously in the background (no download popups).

2. **Option B (Direct browser file)**:
   Simply open `manual_review.html` in your browser. It loads the pre-bundled `manual_review_data.js` instantly.
   - Click **Export** to save `manual_classifications.json`.

The dashboard derives the queue size and unclassified percentage from the loaded review data. To refresh the bundled queue after updating chapter classifications, run:

```bash
python export_for_review.py
```

This regenerates both `manual_review_data.json` and `manual_review_data.js`; the exporter includes the current corpus question total for the dashboard.

3. **Apply classifications into the dataset**:
   ```bash
   python apply_manual_classifications.py
   ```
   *(No file path argument needed! It automatically finds and loads `manual_classifications.json`)*.


