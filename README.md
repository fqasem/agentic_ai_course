# Coursera Agentic AI Coursework

This repository collects notebooks and supporting code from hands-on coursework on building AI agents. The activities cover tool use, reflection, research workflows, and multi-agent systems. Each activity is self-contained in its own folder; there is no single dependency list for the entire repository.

## Activities

| Activity | What it covers |
| --- | --- |
| [Adding a component level eval to research workflow](Adding%20a%20component%20level%20eval%20to%20research%20workflow/) | Evaluating an individual component in a research workflow |
| [Email Assistant](Email%20Assistant/) | An email-management agent and supporting service |
| [Graded assignment: Agentic Workflows](Graded_assignment_agentic_workflow/) | Graded work on agentic workflows |
| [Graded assignment: Tool Use and Reflective Agents](Graded_assignment_research_assistant/) | Tool use and reflection in a research assistant |
| [Graded assignment: Reflection in a Research Agent](Graded_assignment_revised_essay/) | Reflection applied to a research agent |
| [Market Research Team](Market%20Research%20Team/) | A multi-agent market research workflow |
| [Turning functions into tools](Turning%20functions%20into%20tools/) | Exposing Python functions as agent tools |
| [Chart generation](chart_generation/) | Generating and refining visualizations with reflection |
| [Customer service agent](customer%20service%20agent%20code%20plan/) | Customer-service pipelines and agents |
| [SQL improvement](improving_sql/) | Generating and refining SQL with reflection |

Most activities include a Jupyter notebook, helper code, and (where needed) a folder-specific `requirements.txt`. Open the relevant folder to see its complete materials.

## Getting started

Use Python and Jupyter. Install dependencies for one activity at a time, using that activity's requirements file.

### Windows (PowerShell)

From the repository root, replace `<activity-folder>` with the folder you want to run:

```powershell
cd "<activity-folder>"
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m jupyter lab
```

If an activity does not include `requirements.txt`, follow the setup instructions in its notebook.

### macOS or Linux

```bash
cd "<activity-folder>"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter lab
```

Open the notebook in that activity's folder and follow its cells in order. Some notebooks call external model or search services; check the notebook's setup cells for required credentials and configuration. Store any API keys in a local `.env` file or environment variables, never in notebook cells or committed files.

## Repository notes

- Keep each activity's dependencies isolated; package requirements can differ between activities.
- Some notebooks create local databases, charts, logs, or other outputs when run. The `.gitignore` excludes known generated files and common local Python/Jupyter artifacts.
- Notebooks and their outputs are part of the learning materials and are not globally ignored.
