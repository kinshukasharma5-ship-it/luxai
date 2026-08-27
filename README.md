# LuxAI — Luxury Fashion Intelligence Web Platform

A beautiful web interface for the Luxury Fashion AI assistant. Choose between two modes:

- **Mode 1: Client Concierge** — Personalised product recommendations
- **Mode 2: Trend Insights** — Natural language trend analysis

## Installation & Setup

### Step 1: Install Dependencies

Open Command Prompt and run:

```
pip install -r requirements.txt
```

### Step 2: Run the Server

In the same folder, type:

```
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

### Step 3: Open in Browser

Go to: **http://localhost:5000**

That's it! You now have a luxury fashion AI assistant running in your browser.

---

## How to Use

### Mode 1: Client Concierge
1. Click the **Client Concierge** card
2. Select a client name from the dropdown
3. Click **Get Recommendations**
4. See personalised product picks with scores

### Mode 2: Trend Insights
1. Click the **Trend Insights** card
2. Type a question like:
   - "How are handbags trending?"
   - "Which watches are performing best?"
   - "Show me shoe sentiment"
3. Click **Analyse Trends**
4. View market analysis and top products

---

## File Structure

```
.
├── app.py                 # Flask web server
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Web interface (HTML/CSS/JavaScript)
└── README.md             # This file
```

---

## Troubleshooting

**Port already in use?**
```
python app.py --port 5001
```

**Dependencies not installing?**
```
pip install --upgrade pip
pip install -r requirements.txt
```

**Page not loading?**
- Make sure the Flask server is running (you should see "Running on..." in terminal)
- Refresh the browser (Ctrl+R or Cmd+R)
- Check that you're visiting `http://localhost:5000` (not `http://127.0.0.1:5000`)

---

## Features

✓ Modern luxury brand aesthetic  
✓ Responsive mobile-friendly design  
✓ Real-time product recommendations  
✓ Natural language trend queries  
✓ Client profile display  
✓ Sentiment analysis  
✓ Zero external CSS libraries (pure HTML/CSS)

---

Enjoy exploring luxury fashion trends with LuxAI! 👔✨
