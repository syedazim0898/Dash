# Implementation Details

## Architecture Overview

This project consists of two main components:

1. **React/JavaScript Frontend**: A rich text editor component built with Tiptap
2. **Python/Dash Backend**: A Dash component wrapper that enables integration with Dash applications

## Frontend Architecture

### React Component (`src/TiptapMention.jsx`)

The React component is built using:

- **@tiptap/react**: Provides React hooks for managing the Tiptap editor
- **@tiptap/starter-kit**: Includes essential extensions (bold, italic, heading, lists, code blocks, etc.)
- **@tiptap/extension-mention**: Adds @mention functionality

#### Key Features

1. **Editor State Management**
   - Uses React hooks to manage editor state
   - Maintains a list of detected mentions
   - Tracks editor content (HTML, text, JSON)

2. **Mention System**
   - Custom MentionList component for suggestion dropdown
   - Filters suggestions based on user input
   - Keyboard navigation support (Arrow keys, Enter, Escape)
   - Visual highlighting of mentions

3. **Callbacks & Event Handling**
   - `onUpdate`: Fired whenever the editor content changes
   - Extracts mention data from the content
   - Passes updates to Dash via props

#### Code Structure

```javascript
TiptapMention.jsx
├── MentionList Component
│   ├── Keyboard navigation handlers
│   ├── Item selection logic
│   └── Suggestion rendering
└── TiptapMention Main Component
    ├── Editor initialization
    ├── Mention extension configuration
    ├── Update handler
    └── Props handling
```

### Build Configuration

**webpack.config.js** configures:

- Entry point: `src/index.js`
- Output: `build/index.js` (UMD format)
- Loaders for JSX, CSS, and Babel transpilation
- External dependencies: React and React-DOM from Dash

## Backend Architecture

### Python Component (`dash_tiptap_mention/component.py`)

The Python wrapper component:

1. **Exposes Dash Interface**
   - `TiptapMentionComponent()` function for creating editor instances
   - Proper parameter validation and documentation
   - Integration with Dash callback system

2. **State Management**
   - Uses `dcc.Store` to persist editor state
   - Provides structured data format for callbacks
   - Supports multiple editor instances

3. **Props & Configuration**
   - Accepts initial content and suggestions
   - Configurable placeholder and editability
   - Custom styling support

### Data Flow

```
┌─────────────────────────────────────────────────────────────┐
│ Dash Application (Python)                                   │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ TiptapMentionComponent                               │  │
│  │ (Python Wrapper)                                     │  │
│  └───────────────────────┬────────────────────────────┘  │
│                          │                                 │
│                          ▼                                 │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ dcc.Store (Editor Data)                              │  │
│  │ - html_content                                       │  │
│  │ - text_content                                       │  │
│  │ - mentions                                           │  │
│  │ - is_empty                                           │  │
│  └──────────────────────────────────────────────────────┘  │
│                          │                                 │
│                          ▼                                 │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ Dash Callbacks (Python)                              │  │
│  │ - Process editor data                                │  │
│  │ - Update other components                            │  │
│  │ - Perform backend operations                         │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
                          ▲
                          │
┌─────────────────────────────────────────────────────────────┐
│ Browser (JavaScript/React)                                  │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ React Component                                      │  │
│  │ (TiptapMention)                                      │  │
│  │ - Tiptap Editor Instance                             │  │
│  │ - Mention Extension                                  │  │
│  │ - MentionList Component                              │  │
│  └──────────────────────────────────────────────────────┘  │
│                          │                                 │
│  Updates on user input   │ Sends data to Dash             │
│  (typing, selection, etc)│                                 │
│                          ▼                                 │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ Dash Store Update                                    │  │
│  │ (via clientside callback or server)                  │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

## Component Integration Points

### 1. Configuration Props

Props passed from Python to React:

```python
{
    'id': 'editor-1',
    'data-content': '<p>Initial content</p>',
    'data-suggestions': '[{"id": "1", "label": "Alice"}]',
    'data-placeholder': 'Start typing...',
    'data-editable': 'true'
}
```

### 2. Event Handling

Mention detection and content updates flow through:

1. User types in editor
2. Tiptap detects changes
3. React component processes changes
4. `onUpdate` callback extracts mention data
5. Data is passed to Dash store
6. Dash callbacks are triggered

### 3. Suggestion Rendering

When user types `@`:

1. Tiptap mention extension activates
2. Text after `@` is extracted as query
3. `getMentionSuggestions()` filters suggestions
4. MentionList component renders filtered items
5. User selects item with keyboard or mouse
6. Mention is inserted into document

## Installation & Deployment

### Development Setup

1. **Node.js Setup**
   ```bash
   npm install
   npm run dev  # Watch mode for development
   ```

2. **Python Setup**
   ```bash
   pip install -r requirements.txt
   python demo/app.py
   ```

### Production Build

1. **Build React Component**
   ```bash
   npm run build
   # Output: build/index.js
   ```

2. **Package for Distribution**
   ```bash
   python setup.py sdist bdist_wheel
   # Creates: dist/dash-tiptap-mention-1.0.0.tar.gz
   ```

## Styling & Customization

### Default Styles (`src/TiptapMention.css`)

- Editor container styling
- Text formatting styles
- Mention highlighting
- Mention list dropdown styling

### Custom Styling

Users can customize by:

1. **CSS Classes**
   ```python
   TiptapMentionComponent(
       id='editor',
       className='my-custom-editor my-dark-theme'
   )
   ```

2. **Inline Styles**
   ```python
   TiptapMentionComponent(
       id='editor',
       style={
           'maxWidth': '600px',
           'border': '2px solid blue'
       }
   )
   ```

3. **CSS Overrides**
   ```css
   .my-custom-editor .editor-content {
       font-size: 18px;
       line-height: 1.8;
   }
   ```

## Performance Optimization

### 1. Mention Suggestion Filtering

- Filtering done client-side (fast)
- No API calls for basic suggestions
- Extensible for async suggestions

### 2. Editor Updates

- Batched updates to reduce re-renders
- Selective prop updates
- Memoized callbacks

### 3. State Management

- Efficient data structures
- Minimal state trees
- Optimized diff detection

## Security Considerations

1. **HTML Content**
   - Tiptap properly escapes HTML
   - No XSS vulnerabilities in default usage
   - Always sanitize user input on the backend

2. **Mention Handling**
   - Mention IDs are customizable
   - Backend should validate mention IDs
   - Implement permission checks on backend

3. **File Uploads**
   - Not currently supported
   - Can be added via custom extensions

## Testing

### Unit Testing (Frontend)

```javascript
// Example test for MentionList component
import { render, screen } from '@testing-library/react';
import MentionList from './TiptapMention';

test('renders mention items', () => {
    const items = [
        { id: '1', label: 'Alice' },
        { id: '2', label: 'Bob' }
    ];
    render(<MentionList items={items} />);
    expect(screen.getByText('Alice')).toBeInTheDocument();
});
```

### Integration Testing (Backend)

```python
# Example test for component rendering
import dash
from dash_tiptap_mention import TiptapMentionComponent

def test_component_renders():
    component = TiptapMentionComponent(
        id='test-editor',
        suggestions=[{'id': '1', 'label': 'Test'}]
    )
    assert component.id == 'test-editor'
```

## Troubleshooting Guide

### Issue: Component Not Rendering

**Cause**: JavaScript bundle not built or not loaded

**Solution**:
```bash
npm run build
# Ensure build/index.js exists and is referenced in index.html
```

### Issue: Mentions Not Detected

**Cause**: Mention extension not properly configured

**Solution**:
- Verify suggestions array is properly formatted
- Check browser console for errors
- Ensure @ symbol triggers the mention mode

### Issue: Styling Not Applied

**Cause**: CSS file not loaded or CSS conflicts

**Solution**:
```python
# Import custom CSS if needed
import dash
app = dash.Dash(__name__, external_stylesheets=['custom.css'])
```

### Issue: Performance Degradation with Large Documents

**Cause**: Too many mentions or large content size

**Solution**:
- Pagination for suggestions
- Lazy loading of content
- Debounce update callbacks

## Future Enhancements

1. **Async Suggestion Loading**
   - Load suggestions from API
   - Debounced requests
   - Caching layer

2. **Rich Mention UI**
   - Avatar images for mentions
   - User status indicators
   - Mention count badges

3. **Export Formats**
   - Markdown export
   - PDF export with mention highlighting
   - Word document export

4. **Collaboration Features**
   - Real-time synchronization
   - Presence awareness
   - Conflict resolution

5. **Advanced Editing**
   - Table support
   - Math formulas
   - Embedded media
   - Custom blocks

## Contributing

To contribute:

1. Fork the repository
2. Create a feature branch
3. Make changes with proper testing
4. Submit a pull request

## License

MIT License - See LICENSE file
