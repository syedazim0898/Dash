# Dash Tiptap Mention Component

A powerful, production-ready Dash component that integrates the Tiptap rich text editor with @mention functionality. This component enables seamless mention management and reactive updates within Dash applications.

## Features

- 🎯 **@Mention Support**: Full integration with Tiptap's mention extension
- 🎨 **Rich Text Editing**: Complete rich text editing capabilities (bold, italic, lists, etc.)
- ⚡ **Reactive Updates**: Seamless integration with Dash callbacks
- 🔧 **Configurable Suggestions**: Easy customization of mention suggestions
- 📊 **State Management**: Full access to editor state (HTML, text, mentions, etc.)
- 🎭 **Customizable UI**: Flexible styling and appearance options
- 📱 **Responsive Design**: Works great on desktop and mobile devices

## Quick Start

### Installation

1. Clone or download this repository
2. Install dependencies:

```bash
cd tiptap_mention_component
npm install
pip install -r requirements.txt
```

3. Build the React component:

```bash
npm run build
```

### Basic Usage

```python
from dash import Dash, html, Input, Output, callback
from dash_tiptap_mention import TiptapMentionComponent

app = Dash(__name__)

suggestions = [
    {'id': '1', 'label': 'Alice Johnson'},
    {'id': '2', 'label': 'Bob Smith'},
    {'id': '3', 'label': 'Charlie Brown'},
]

app.layout = html.Div([
    TiptapMentionComponent(
        id='editor',
        content='<p>Start typing...</p>',
        suggestions=suggestions
    ),
    html.Div(id='output')
])

@callback(
    Output('output', 'children'),
    Input('editor', 'data')
)
def update_output(editor_data):
    if not editor_data or not editor_data.get('mentions'):
        return 'No mentions yet'
    mentions = editor_data.get('mentions', [])
    mention_list = ', '.join([m.get('label', '') for m in mentions])
    return f'Mentions: {mention_list}'

if __name__ == '__main__':
    app.run_server(debug=True)
```

## Component API

### TiptapMentionComponent

Create a Tiptap editor with mention support.

#### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `id` | string | required | Component ID for Dash callbacks |
| `content` | string | `''` | Initial HTML content of the editor |
| `suggestions` | list | `[]` | List of `{id, label}` objects for mention suggestions |
| `placeholder` | string | `'Start typing or @mention someone...'` | Editor placeholder text |
| `editable` | bool | `True` | Whether the editor is editable |
| `className` | string | `''` | CSS class names to apply |
| `style` | dict | `{}` | Inline CSS styles |

#### Data Structure

The component exposes data through the `data` property with the following structure:

```json
{
  "html": "<p>HTML content here</p>",
  "text": "Plain text content here",
  "mentions": [
    {"id": "1", "label": "Alice Johnson"},
    {"id": "2", "label": "Bob Smith"}
  ],
  "isEmpty": false,
  "json": { /* ProseMirror JSON representation */ }
}
```

## Usage Examples

### Example 1: Basic Editor with Real-time Mention Detection

```python
from dash import Dash, html, Input, Output, callback
from dash_tiptap_mention import TiptapMentionComponent

app = Dash(__name__)

suggestions = [
    {'id': '1', 'label': 'Alice'},
    {'id': '2', 'label': 'Bob'},
    {'id': '3', 'label': 'Charlie'},
]

app.layout = html.Div([
    html.H1('Mention Tracker'),
    TiptapMentionComponent(
        id='editor',
        suggestions=suggestions,
        placeholder='Type @ to mention someone...'
    ),
    html.H3('Detected Mentions:'),
    html.Div(id='mentions-list'),
    html.H3('Editor Content:'),
    html.Pre(id='content-display')
])

@callback(
    [Output('mentions-list', 'children'),
     Output('content-display', 'children')],
    Input('editor', 'data')
)
def update_display(editor_data):
    if not editor_data:
        return 'No data', 'No data'
    
    mentions = editor_data.get('mentions', [])
    text = editor_data.get('text', '')
    
    mention_items = [html.Div(f"@{m['label']}") for m in mentions]
    
    return mention_items or 'No mentions', text
```

### Example 2: Multi-user Collaboration Simulation

```python
from dash import Dash, html, Input, Output, State, callback, ALL
from dash_tiptap_mention import TiptapMentionComponent

app = Dash(__name__)

team_members = [
    {'id': '1', 'label': 'Frontend Team'},
    {'id': '2', 'label': 'Backend Team'},
    {'id': '3', 'label': 'QA Team'},
    {'id': '4', 'label': 'DevOps Team'},
]

app.layout = html.Div([
    html.H1('Team Notification System'),
    
    html.Div([
        html.Label('Select teams to notify:'),
        html.Div(id='team-selector'),
    ], style={'marginBottom': '20px'}),
    
    TiptapMentionComponent(
        id='notification-editor',
        suggestions=team_members,
        placeholder='Type your message and @mention teams...'
    ),
    
    html.Button('Send Notification', id='send-button', n_clicks=0),
    html.Div(id='notification-history', style={'marginTop': '20px'})
])

@callback(
    Output('notification-history', 'children'),
    Input('send-button', 'n_clicks'),
    State('notification-editor', 'data'),
    prevent_initial_call=True
)
def send_notification(n_clicks, editor_data):
    if not editor_data or not editor_data.get('mentions'):
        return 'No teams mentioned'
    
    mentions = editor_data.get('mentions', [])
    message = editor_data.get('text', '')
    
    notification = html.Div([
        html.P(f'Message: {message}'),
        html.P(f"Notified: {', '.join([m['label'] for m in mentions])}")
    ], style={'border': '1px solid #ccc', 'padding': '10px', 'marginBottom': '10px'})
    
    return notification
```

## Project Structure

```
tiptap_mention_component/
├── src/                              # React source code
│   ├── index.js                     # Main entry point
│   ├── TiptapMention.jsx            # React component
│   └── TiptapMention.css            # Component styles
├── dash_tiptap_mention/             # Python package
│   ├── __init__.py                  # Package initialization
│   └── component.py                 # Dash component wrapper
├── demo/                            # Demo application
│   └── app.py                       # Dash demo app
├── build/                           # Compiled JavaScript (generated)
│   └── index.js                     # Bundled component
├── package.json                     # Node.js dependencies
├── webpack.config.js                # Webpack configuration
├── setup.py                         # Python package setup
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── IMPLEMENTATION.md                # Detailed implementation info
└── Dockerfile                       # Docker configuration
```

## Technology Stack

### Frontend
- **React**: 18.2.0 - UI library
- **Tiptap**: 2.1.13 - Rich text editor framework
- **@tiptap/extension-mention**: 2.1.13 - Mention extension for Tiptap
- **Webpack**: 5.89.0 - Module bundler
- **Babel**: 7.23.0 - JavaScript compiler

### Backend
- **Dash**: 2.14.1 - Python web framework
- **Flask**: 2.3.0 - Web server
- **Python**: 3.8+

## Installation & Setup

### Prerequisites

- Node.js 14+ and npm
- Python 3.8+
- pip

### Step-by-Step Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd tiptap_mention_component
```

2. **Install Node.js dependencies**
```bash
npm install
```

3. **Build the React component**
```bash
npm run build
```

4. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

5. **Run the demo application**
```bash
python demo/app.py
```

6. **Open in browser**
Navigate to `http://localhost:8050`

## Running the Demo

The demo application showcases all features of the component:

```bash
cd tiptap_mention_component
python demo/app.py
```

Visit `http://localhost:8050` to see the demo in action.

## Development

### Watch Mode (for development)

```bash
npm run dev
```

This starts webpack in watch mode, automatically rebuilding on file changes.

### Development Server

```bash
npm start
```

This starts the webpack dev server for hot module reloading.

## Advanced Configuration

### Custom Styles

```python
app.layout = html.Div([
    TiptapMentionComponent(
        id='editor',
        suggestions=suggestions,
        className='my-custom-class',
        style={
            'maxWidth': '600px',
            'margin': '20px auto'
        }
    )
])
```

### Readonly Editor

```python
TiptapMentionComponent(
    id='editor',
    content='<p>This is read-only content</p>',
    suggestions=suggestions,
    editable=False
)
```

## Troubleshooting

### Component not rendering?

1. Ensure the React component is built: `npm run build`
2. Check that the JavaScript file is in the `build/` directory
3. Verify that the Python package can import the component

### Mentions not appearing?

1. Check that suggestions are properly formatted: `[{'id': '1', 'label': 'Name'}]`
2. Ensure @ is typed followed by search text
3. Check browser console for JavaScript errors

### Styling issues?

1. Verify CSS file is loaded (check browser DevTools)
2. Check for CSS conflicts with other components
3. Use CSS-in-JS or scoped styles if needed

## API Reference

### Component Events & Data

The component automatically updates its data store with every change:

```python
@callback(
    Output('output', 'children'),
    Input('editor', 'data')
)
def on_editor_change(editor_data):
    # editor_data contains:
    # - 'html': HTML content
    # - 'text': Plain text
    # - 'mentions': List of mention objects
    # - 'isEmpty': Boolean
    # - 'json': ProseMirror JSON
    pass
```

## Performance Considerations

- The component efficiently handles large documents
- Mention suggestions are filtered client-side for responsiveness
- State updates are batched to minimize re-renders

## Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues, questions, or suggestions, please open an issue on GitHub.

## Roadmap

- [ ] Custom mention rendering
- [ ] Emoji support
- [ ] Mention autocompletion with async data loading
- [ ] Export to multiple formats (PDF, Markdown, etc.)
- [ ] Collaborative editing support
- [ ] Real-time synchronization
- [ ] Mobile app support (React Native)

## Changelog

### Version 1.0.0 (Initial Release)

- Initial release with core features
- Tiptap editor integration
- @mention support
- Dash callback integration
- Full documentation
- Demo application


