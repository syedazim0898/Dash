# Getting Started Guide

## Quick Start (5 minutes)

### Prerequisites

- Node.js 14+ and npm
- Python 3.8+
- pip

### Step 1: Setup

```bash
# Navigate to project directory
cd tiptap_mention_component

# Install Node dependencies
npm install

# Install Python dependencies
pip install -r requirements.txt
```

### Step 2: Build

```bash
# Build the React component
npm run build
```

### Step 3: Run

```bash
# Start the demo application
python demo/app.py
```

### Step 4: View

Open your browser to `http://localhost:8050`

## Detailed Setup Instructions

### Option A: Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd tiptap_mention_component
   ```

2. **Install dependencies**
   ```bash
   npm install
   pip install -r requirements.txt
   ```

3. **Build the component**
   ```bash
   npm run build
   ```

4. **Run the demo**
   ```bash
   python demo/app.py
   ```

5. **Access the application**
   - URL: `http://localhost:8050`
   - The demo includes an interactive editor with all features

### Option B: Docker Setup

1. **Build the Docker image**
   ```bash
   docker build -t dash-tiptap-mention:latest .
   ```

2. **Run the container**
   ```bash
   docker run -p 8050:8050 dash-tiptap-mention:latest
   ```

3. **Access the application**
   - URL: `http://localhost:8050`

### Option C: Development with Hot Reload

For active development with automatic rebuilding:

1. **Terminal 1 - Watch React changes**
   ```bash
   npm run dev
   ```

2. **Terminal 2 - Run Dash app**
   ```bash
   python demo/app.py
   ```

Changes to React files will be automatically built and reflected in the browser.

## Project Structure Overview

```
tiptap_mention_component/
│
├── src/                          # React/JavaScript source
│   ├── index.js                 # Entry point
│   ├── TiptapMention.jsx        # Main React component
│   └── TiptapMention.css        # Component styling
│
├── dash_tiptap_mention/         # Python package
│   ├── __init__.py             # Package initialization
│   └── component.py            # Dash component wrapper
│
├── demo/                        # Demo application
│   └── app.py                  # Example Dash app
│
├── build/                       # Compiled JavaScript (generated)
│   └── index.js                # Bundled component
│
├── package.json                # Node.js configuration
├── webpack.config.js           # Webpack bundler config
├── .babelrc                    # Babel transpiler config
├── setup.py                    # Python package setup
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Docker configuration
├── .dockerignore               # Docker ignore file
├── README.md                   # Project documentation
└── IMPLEMENTATION.md           # Technical details
```

## Configuration Files

### package.json

Defines Node.js dependencies and build scripts:

```json
{
  "scripts": {
    "build": "webpack --mode production",
    "dev": "webpack --mode development --watch",
    "start": "webpack serve --mode development"
  },
  "dependencies": {
    "@tiptap/core": "^2.1.13",
    "@tiptap/react": "^2.1.13",
    "@tiptap/extension-mention": "^2.1.13"
  }
}
```

### requirements.txt

Python dependencies for the Dash application:

```
dash==2.14.1
dash-bootstrap-components==1.5.0
flask==2.3.0
```

### Dockerfile

Multi-stage Docker build:
- Stage 1: Builds React component using Node.js
- Stage 2: Creates final image with Python and built component

## Common Commands

### Development

```bash
# Install dependencies
npm install
pip install -r requirements.txt

# Build React component
npm run build

# Watch for changes (hot reload)
npm run dev

# Run demo application
python demo/app.py

# Run with specific port
python demo/app.py --port 9000
```

### Docker

```bash
# Build image
docker build -t dash-tiptap-mention .

# Run container
docker run -p 8050:8050 dash-tiptap-mention

# Run with environment variables
docker run -p 8050:8050 -e DEBUG=true dash-tiptap-mention

# Run in background
docker run -d -p 8050:8050 --name tiptap-demo dash-tiptap-mention

# View logs
docker logs tiptap-demo

# Stop container
docker stop tiptap-demo
```

### Python Package

```bash
# Install in development mode
pip install -e .

# Build distribution packages
python setup.py sdist bdist_wheel

# Upload to PyPI (requires credentials)
twine upload dist/*
```

## Usage Examples

### Basic Example

```python
from dash import Dash, html, callback, Input, Output
from dash_tiptap_mention import TiptapMentionComponent

app = Dash(__name__)

suggestions = [
    {'id': '1', 'label': 'Alice'},
    {'id': '2', 'label': 'Bob'},
    {'id': '3', 'label': 'Charlie'},
]

app.layout = html.Div([
    TiptapMentionComponent(
        id='my-editor',
        suggestions=suggestions,
        content='<p>Start typing...</p>'
    ),
    html.Div(id='output')
])

@callback(
    Output('output', 'children'),
    Input('my-editor', 'data')
)
def update_output(editor_data):
    if editor_data and editor_data.get('mentions'):
        return f"Mentions: {len(editor_data['mentions'])}"
    return "No mentions"

if __name__ == '__main__':
    app.run_server(debug=True)
```

### Advanced Example with Multiple Editors

```python
from dash import Dash, html, dcc, callback, Input, Output, State
from dash_tiptap_mention import TiptapMentionComponent

app = Dash(__name__)

team_members = [
    {'id': 'frontend', 'label': 'Frontend Team'},
    {'id': 'backend', 'label': 'Backend Team'},
    {'id': 'qa', 'label': 'QA Team'},
]

app.layout = html.Div([
    html.H1('Team Communication'),
    
    html.Div([
        html.Label('Create Task:'),
        TiptapMentionComponent(
            id='task-editor',
            suggestions=team_members,
            placeholder='Describe task and mention teams...'
        ),
        html.Button('Create Task', id='create-btn', n_clicks=0),
    ], style={'marginBottom': '20px'}),
    
    html.Div([
        html.Label('Send Notification:'),
        TiptapMentionComponent(
            id='notification-editor',
            suggestions=team_members,
            placeholder='Type notification and mention teams...'
        ),
        html.Button('Send', id='send-btn', n_clicks=0),
    ], style={'marginBottom': '20px'}),
    
    dcc.Store(id='task-history'),
    html.Div(id='output')
])

@callback(
    Output('task-history', 'data'),
    Input('create-btn', 'n_clicks'),
    State('task-editor', 'data'),
    prevent_initial_call=True
)
def create_task(n_clicks, editor_data):
    if not editor_data:
        return []
    
    task = {
        'id': n_clicks,
        'content': editor_data.get('text'),
        'mentions': editor_data.get('mentions', [])
    }
    return [task]

@callback(
    Output('output', 'children'),
    Input('task-history', 'data')
)
def display_tasks(tasks):
    if not tasks:
        return 'No tasks yet'
    
    return html.Div([
        html.Div([
            html.P(f"Task: {task['content']}"),
            html.P(f"Assigned to: {', '.join([m['label'] for m in task['mentions']])}")
        ], style={'border': '1px solid #ccc', 'padding': '10px', 'marginBottom': '10px'})
        for task in tasks
    ])

if __name__ == '__main__':
    app.run_server(debug=True)
```

## Troubleshooting

### Issue: "Module not found" error

```
Error: Cannot find module '@tiptap/core'
```

**Solution**: Install Node dependencies
```bash
npm install
```

### Issue: "Python module not found" error

```
ModuleNotFoundError: No module named 'dash'
```

**Solution**: Install Python dependencies
```bash
pip install -r requirements.txt
```

### Issue: Port 8050 already in use

```
Address already in use
```

**Solution**: Use a different port
```bash
python demo/app.py --port 9000
```

Or kill the existing process:
```bash
lsof -i :8050  # Find process
kill -9 <PID>  # Kill process
```

### Issue: Component not rendering in browser

1. Check browser console for errors (F12)
2. Verify build was successful: `ls -la build/index.js`
3. Clear browser cache (Ctrl+Shift+Delete)
4. Rebuild the component: `npm run build`

### Issue: Mentions dropdown not appearing

1. Ensure suggestions are formatted correctly: `[{'id': '1', 'label': 'Name'}]`
2. Check that @ symbol is being typed
3. Verify no CSS conflicts are hiding the dropdown
4. Check browser console for errors

## Performance Tips

1. **Limit suggestion list size**: Keep under 50 items for best performance
2. **Use pagination**: For large suggestion lists, implement pagination
3. **Debounce updates**: Use Dash's clientside callbacks for heavy computations
4. **Optimize styling**: Minimize CSS rules for better rendering

## Next Steps

1. **Read the full documentation**: See [README.md](README.md)
2. **Understand the implementation**: See [IMPLEMENTATION.md](IMPLEMENTATION.md)
3. **Explore the demo**: Run and interact with [demo/app.py](demo/app.py)
4. **Customize for your needs**: Modify component and demo files
5. **Deploy to production**: Use Docker or your preferred hosting

## Getting Help

- Check the troubleshooting section
- Review the documentation files
- Check browser console for errors
- Review Tiptap documentation: https://tiptap.dev
- Check Dash documentation: https://dash.plotly.com

## Next: Building Your App

Once comfortable with the component:

1. Create a new Python file for your application
2. Import `TiptapMentionComponent`
3. Define your suggestions list
4. Build your layout with the component
5. Add callbacks to handle updates
6. Test and deploy

Example template:

```python
from dash import Dash, html, callback, Input, Output
from dash_tiptap_mention import TiptapMentionComponent

app = Dash(__name__)

app.layout = html.Div([
    # Your layout here
    TiptapMentionComponent(
        id='editor',
        suggestions=[{'id': '1', 'label': 'User'}]
    ),
    html.Div(id='output')
])

@callback(Output('output', 'children'), Input('editor', 'data'))
def update(data):
    return str(data)

if __name__ == '__main__':
    app.run_server(debug=True)
```

Happy coding! 🚀
