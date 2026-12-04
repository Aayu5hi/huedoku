<div align="center">

<img src="backgrounds/og-image.png" alt="Huedoku Infinity" width="800">

# Huedoku Infinity

**A colorful twist on classic Sudoku.**

Huedoku is a browser-based Sudoku puzzle game that reimagines the traditional number-placement puzzle through a colorful interface. It combines familiar Sudoku mechanics with a visually distinctive design, offering an interactive experience for both casual players and puzzle enthusiasts.

**Live Demo:** [Play Huedoku Infinity (Unlimited Color Sudoku)](https://huedoku-infinity.onrender.com/)

## Overview

Huedoku Infinity brings the classic 9×9 Sudoku experience to the browser, with an emphasis on accessibility, visual clarity, and interactive gameplay.

Players can generate puzzles, select difficulty levels, fill the grid, and use available assistance features while solving.

## Features

- **Interactive Sudoku Grid** – Play using a dynamic 9×9 puzzle interface.
- **Puzzle Generation** – Generate new puzzles for repeated gameplay.
- **Multiple Difficulty Levels** – Choose a challenge that suits your skill level.
- **Hints and Solutions** – Access assistance when needed.
- **Color-Based Interface** – A distinctive visual approach to traditional Sudoku.
- **Browser-Based Gameplay** – No separate installation required.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web application framework |
| Tornado | Server and request handling |
| HTML / CSS | Interface customization |
| Render | Application hosting |
| Google Search Console | Search indexing and monitoring |

## Project Structure

```text
huedoku/
│
├── app.py                  # Main Streamlit application
├── run.py                  # Custom server configuration
├── requirements.txt        # Python dependencies
├── sitemap.xml             # Search engine sitemap
├── robots.txt              # Crawler instructions
├── googled9d4d055bb9aaf35.html
│                           # Google site verification
│
└── backgrounds/
    ├── logo.png
    └── og-image.png        # Social sharing preview
```

## Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/Aayu5hi/huedoku.git
cd huedoku
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
python3 run.py
```

The application will be available at:

```text
http://localhost:8501
```

## Deployment

Huedoku is deployed on [Render](https://render.com/).

The application uses a custom startup script to configure the Streamlit server and expose additional routes for:

- `sitemap.xml`
- `robots.txt`
- Google Search Console site verification

## SEO and Discoverability

Huedoku includes basic search engine optimization infrastructure:

- XML sitemap for search engine discovery.
- Robots.txt for crawler access instructions.
- Canonical URL configuration.
- Meta descriptions and social sharing metadata.
- Google Search Console integration.

## Author

**Aayushi Dhanda**

Developed as an independent project exploring interactive web applications, Python-based development, and user-focused interface design.

---

*Huedoku Infinity | Sudoku, with a different perspective.*