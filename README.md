# AI Tutor for Introductory Python Programming using LLM
Reggie Carbajal | COSC 461

A beginner Python tutor with five tutoring modes, automatic intent detection, short-term conversation history, token counts and a Streamlit chat interface. Uses Qwen2.5-Coder-1.5B-Instruct locally through Hugging Face Transformers; no API key or per-token API fee. A GPU is recommended. Download and compute costs may apply.

## Run in Google Colab (recommended)
Upload `AI_Tutor.ipynb` to https://colab.research.google.com, choose Runtime > Change runtime type > GPU (if available), and run the cells in order. The notebook contains the source and evaluation code; no separate file uploads are needed. The initial model download requires internet access. Run the interactive cell to chat; type `quit` to exit.

## Run the web app locally
From the extracted repository folder, in a terminal:

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The first run downloads model weights. CPU is supported but slower and requires sufficient RAM. If `python` is not recognized on Windows, use `py`. Select a mode or use automatic routing, type a question, and review the response and token counts. Use Reset conversation for a fresh session.

## Testing and evaluation
```sh
python -m unittest -v
python evaluate.py --rate
```
The unit tests use a fake backend to verify routing, prompts, history and validation; they do not establish model answer quality. The evaluation runs the actual model on one case per required module, saves responses, input/output tokens, latency and human ratings in `evaluation_results.csv`. Rate correctness, clarity and educational usefulness independently: 0 = poor, 1 = partial, 2 = good. Maximum 30 points. Do not claim scores until you run and rate the outputs. The notebook provides the same evaluation.

## Repository contents
- `tutor.py`: model, prompts, mode routing and conversation logic
- `app.py`: Streamlit interface
- `evaluate.py`: five test cases and scoring
- `test_tutor.py`: unit tests
- `AI_Tutor.ipynb`: self-contained Colab implementation
- `requirements.txt`: dependencies
- `unit_test_results.txt`: actual unit test log
- `VIDEO_SCRIPT.md`: demonstration guide
- `Project_Report.pdf`: four-page report with measured CPU results and reviewed ratings

## Publish to GitHub
Create a new repository named `python-ai-tutor` on GitHub. Upload the contents of this folder using Add file > Upload files, commit, and copy the repository URL for your submission. Do not upload model weights or secrets. Record the live demonstration using the video guide.

## References
- Course final project handout, AI Tutor for Introductory Python Programming using LLM.
- https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- https://docs.python.org/3/tutorial/

## Completed evaluation
The notebook preserves live outputs. `evaluation_results.csv` contains original entered ratings (30/30); `evaluation_review.csv` contains a stricter response review (23/30). All five modes generated responses. The debugger misidentified the error, the exercise revealed the answer, and feedback incorrectly approved an off-by-one solution. The interactive Colab chat was tested; Streamlit was not live-tested.
