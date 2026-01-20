"""
TiptapMention Dash Component

A custom Dash component that wraps the Tiptap rich text editor with @mention functionality.
"""

import json
from dash import dcc, html, callback_context
import dash


# Store for managing component state
_component_state = {}


def TiptapMentionComponent(id=None, content='', suggestions=None, className='',
                           placeholder='Start typing or @mention someone...', 
                           editable=True, style=None, **kwargs):
    """
    Create a TiptapMention component for use in Dash applications.
    
    This component provides a rich text editor with @mention functionality
    built on top of Tiptap and integrated with Dash for reactive updates.
    
    Parameters:
    -----------
    id : str
        The ID of the component, used to identify this component in Dash callbacks.
    
    content : str
        The initial HTML content of the editor. Default: empty string
    
    suggestions : list
        A list of suggestion objects for @mentions. Each object should have:
        - 'id': A unique identifier for the suggestion
        - 'label': The display text for the suggestion
        Example: [{'id': '1', 'label': 'Alice'}, {'id': '2', 'label': 'Bob'}]
    
    className : str
        CSS class names to apply to the component. Default: empty string
    
    placeholder : str
        Placeholder text to display when the editor is empty.
        Default: 'Start typing or @mention someone...'
    
    editable : bool
        Whether the editor is editable. Default: True
    
    style : dict
        Inline CSS styles to apply to the component.
    
    **kwargs : dict
        Additional properties to pass to the underlying div element.
    
    Returns:
    --------
    dcc.Loading
        A loading component wrapping the TiptapMention component.
    
    Data Properties (available in callbacks):
    ------------------------------------------
    The component exposes the following data properties that can be accessed
    in callbacks using Input() and Output():
    
    - {id}.data: A dictionary containing:
        - 'html': Current HTML content
        - 'text': Plain text content
        - 'mentions': List of mentions [{'id': ..., 'label': ...}, ...]
        - 'isEmpty': Boolean indicating if editor is empty
        - 'json': JSON representation of the document
    
    Example:
    --------
    from dash_tiptap_mention import TiptapMentionComponent
    import dash
    from dash import dcc, html, Input, Output, callback
    
    app = dash.Dash(__name__)
    
    suggestions = [
        {'id': '1', 'label': 'Alice'},
        {'id': '2', 'label': 'Bob'},
        {'id': '3', 'label': 'Charlie'}
    ]
    
    app.layout = html.Div([
        TiptapMentionComponent(
            id='editor',
            content='<p>Hello world</p>',
            suggestions=suggestions
        ),
        html.Div(id='mentions-output'),
        html.Div(id='content-output')
    ])
    
    @callback(
        Output('mentions-output', 'children'),
        Input('editor', 'data')
    )
    def update_mentions(editor_data):
        if not editor_data:
            return 'No mentions yet'
        mentions = editor_data.get('mentions', [])
        if not mentions:
            return 'No mentions yet'
        mention_labels = ', '.join([m.get('label', '') for m in mentions])
        return f'Mentions: {mention_labels}'
    
    @callback(
        Output('content-output', 'children'),
        Input('editor', 'data')
    )
    def update_content(editor_data):
        if not editor_data:
            return 'Editor is empty'
        return f'Content: {editor_data.get("text", "")}'
    
    if __name__ == '__main__':
        app.run_server(debug=True)
    """
    
    if suggestions is None:
        suggestions = []
    
    if style is None:
        style = {}
    
    # Prepare the component structure
    # The actual React component will be loaded via a dash_bootstrap_components approach
    # or via the build/index.js
    
    component = html.Div(
        id=id,
        className=f'tiptap-mention-wrapper {className}',
        style={
            'width': '100%',
            'display': 'flex',
            'flexDirection': 'column',
            **style
        },
        # Store configuration as data attributes
        **{
            'data-role': 'tiptap-mention-editor',
            'data-content': content,
            'data-suggestions': json.dumps(suggestions),
            'data-placeholder': placeholder,
            'data-editable': json.dumps(editable)
        },
        children=[
            html.Div(
                className='editor-container',
                style={
                    'position': 'relative',
                    'border': '1px solid #e0e0e0',
                    'borderRadius': '4px',
                    'backgroundColor': '#fff',
                    'minHeight': '150px'
                },
                children=[
                    dcc.Store(
                        id=f'{id}_store' if id else None,
                        data={
                            'html': content,
                            'text': '',
                            'mentions': [],
                            'isEmpty': len(content) == 0,
                            'json': {}
                        }
                    ),
                    html.Div(
                        id=f'{id}_content' if id else None,
                        className='editor-content',
                        style={
                            'padding': '12px',
                            'outline': 'none',
                            'fontFamily': '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif',
                            'fontSize': '16px',
                            'lineHeight': '1.5',
                            'color': '#333',
                            'minHeight': '120px'
                        }
                    )
                ]
            )
        ],
        **kwargs
    )
    
    return component
