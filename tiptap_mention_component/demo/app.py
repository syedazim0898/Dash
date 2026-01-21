"""
Demo Dash Application with TiptapMention Component

This application demonstrates the TiptapMention component's functionality,
including @mention support and reactive updates across components.
"""

import dash
from dash import dcc, html, Input, Output, State, callback, ALL, clientside_callback
import json
from datetime import datetime
import re


# Initialize the Dash app
app = dash.Dash(__name__)
app.title = "TiptapMention Demo"


# Define suggestions for @mentions
SUGGESTIONS = [
    {'id': '1', 'label': 'Alice Johnson'},
    {'id': '2', 'label': 'Bob Smith'},
    {'id': '3', 'label': 'Charlie Brown'},
    {'id': '4', 'label': 'Diana Prince'},
    {'id': '5', 'label': 'Eve Wilson'},
    {'id': '6', 'label': 'Frank Miller'},
    {'id': '7', 'label': 'Grace Lee'},
    {'id': '8', 'label': 'Henry Davis'},
]


# Define the app layout
app.layout = html.Div(
    style={
        'fontFamily': '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
        'maxWidth': '1200px',
        'margin': '0 auto',
        'padding': '20px',
        'backgroundColor': '#f9fafb'
    },
    children=[
        # Header
        html.Div([
            html.H1('TiptapMention Component Demo', style={'color': '#1f2937', 'marginBottom': '10px'}),
            html.P(
                'A rich text editor with @mention functionality integrated with Dash',
                style={'color': '#6b7280', 'fontSize': '16px'}
            )
        ], style={'marginBottom': '30px', 'borderBottom': '2px solid #e5e7eb', 'paddingBottom': '20px'}),

        # Main content grid
        html.Div([
            # Left column - Editor
            html.Div([
                html.H2('Editor', style={'color': '#1f2937', 'marginTop': '0', 'marginBottom': '15px', 'fontSize': '18px'}),
                
                html.Div([
                    html.Label('Try typing and use @ to mention someone:', 
                              style={'display': 'block', 'marginBottom': '10px', 'color': '#374151', 'fontWeight': '500'}),
                    
                    # Simple contentEditable editor
                    html.Div(
                        id='editor',
                        contentEditable='true',
                        children='Start typing or @mention someone...',
                        style={
                            'marginBottom': '15px',
                            'borderRadius': '6px',
                            'boxShadow': '0 1px 3px rgba(0, 0, 0, 0.1)',
                            'padding': '12px',
                            'border': '1px solid #e0e0e0',
                            'minHeight': '150px',
                            'backgroundColor': '#fff',
                            'fontFamily': '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
                            'fontSize': '16px',
                            'lineHeight': '1.5',
                            'outline': 'none',
                            'color': '#333'
                        }
                    ),
                    
                    # Store to track editor content
                    dcc.Store(
                        id='editor_store',
                        data={
                            'html': 'Start typing or @mention someone...',
                            'text': 'Start typing or @mention someone...',
                            'mentions': [],
                            'isEmpty': False,
                            'json': {}
                        }
                    ),
                    
                    # Buttons removed as requested
                ], style={
                    'backgroundColor': 'white',
                    'padding': '20px',
                    'borderRadius': '6px',
                    'boxShadow': '0 1px 3px rgba(0, 0, 0, 0.1)'
                })
            ], style={
                'flex': '1',
                'marginRight': '30px',
                'minWidth': '0'
            }),

            # Right column - Info panels
            html.Div([
                # Mentions panel
                html.Div([
                    html.H3('Detected Mentions', style={'color': '#1f2937', 'marginTop': '0', 'marginBottom': '15px', 'fontSize': '16px'}),
                    html.Div(
                        id='mentions-output',
                        style={
                            'minHeight': '100px',
                            'padding': '15px',
                            'backgroundColor': '#f3f4f6',
                            'borderRadius': '4px',
                            'color': '#374151',
                            'fontSize': '14px'
                        },
                        children='No mentions yet'
                    )
                ], style={
                    'backgroundColor': 'white',
                    'padding': '20px',
                    'borderRadius': '6px',
                    'boxShadow': '0 1px 3px rgba(0, 0, 0, 0.1)',
                    'marginBottom': '20px'
                }),

                # Content info panel
                html.Div([
                    html.H3('Content Info', style={'color': '#1f2937', 'marginTop': '0', 'marginBottom': '15px', 'fontSize': '16px'}),
                    html.Div(
                        id='content-info',
                        style={
                            'minHeight': '100px',
                            'padding': '15px',
                            'backgroundColor': '#f3f4f6',
                            'borderRadius': '4px',
                            'color': '#374151',
                            'fontSize': '14px',
                            'fontFamily': 'monospace'
                        },
                        children=[
                            html.Div('Character count: 0', style={'marginBottom': '8px'}),
                            html.Div('Word count: 0', style={'marginBottom': '8px'}),
                            html.Div('Is empty: Yes', style={'marginBottom': '8px'}),
                            html.Div('Mention count: 0')
                        ]
                    )
                ], style={
                    'backgroundColor': 'white',
                    'padding': '20px',
                    'borderRadius': '6px',
                    'boxShadow': '0 1px 3px rgba(0, 0, 0, 0.1)',
                    'marginBottom': '20px'
                }),

                # Raw data panel
                html.Div([
                    html.H3('Raw Data', style={'color': '#1f2937', 'marginTop': '0', 'marginBottom': '15px', 'fontSize': '16px'}),
                    html.Details([
                        html.Summary('Click to expand', style={'cursor': 'pointer', 'color': '#3b82f6', 'fontWeight': '500'}),
                        html.Pre(
                            id='raw-data',
                            style={
                                'backgroundColor': '#1f2937',
                                'color': '#e5e7eb',
                                'padding': '12px',
                                'borderRadius': '4px',
                                'overflow-x': 'auto',
                                'fontSize': '12px',
                                'lineHeight': '1.4',
                                'margin': '10px 0 0 0'
                            },
                            children=json.dumps({
                                'html': '<p>Start typing or @mention someone...</p>',
                                'text': 'Start typing or @mention someone...',
                                'mentions': [],
                                'isEmpty': False
                            }, indent=2)
                        )
                    ], style={'marginTop': '10px'})
                ], style={
                    'backgroundColor': 'white',
                    'padding': '20px',
                    'borderRadius': '6px',
                    'boxShadow': '0 1px 3px rgba(0, 0, 0, 0.1)'
                })
            ], style={
                'width': '350px',
                'minWidth': '0'
            })
        ], style={
            'display': 'flex',
            'alignItems': 'flex-start',
            'gap': '20px'
        }),

        # Footer with instructions
        html.Div([
            html.H3('Instructions', style={'color': '#1f2937', 'marginTop': '30px', 'marginBottom': '15px', 'fontSize': '16px'}),
            html.Ul([
                html.Li('Mentions appear in the "Detected Mentions" panel on the right', style={'marginBottom': '10px'}),
                html.Li('Use the buttons to clear or reset the editor content', style={'marginBottom': '10px'}),
                html.Li('The "Raw Data" section shows the complete editor state')
            ], style={'color': '#374151', 'fontSize': '14px', 'lineHeight': '1.6'}),
        ], style={
            'marginTop': '40px',
            'padding': '20px',
            'backgroundColor': 'white',
            'borderRadius': '6px',
            'boxShadow': '0 1px 3px rgba(0, 0, 0, 0.1)',
            'borderLeft': '4px solid #3b82f6'
        }),
        
        # Hidden interval to poll editor content
        dcc.Interval(
            id='editor-interval',
            interval=200,  # Update every 200ms
            n_intervals=0
        ),
        
        # Hidden store to track editor content
        dcc.Store(
            id='editor-content-store',
            data='Start typing or @mention someone...'
        )
    ]
)


# Clientside callback to get editor content from DOM
app.clientside_callback(
    """
    function(n_intervals) {
        const editor = document.getElementById('editor');
        if (!editor) {
            return 'Start typing or @mention someone...';
        }
        return editor.innerHTML;
    }
    """,
    Output('editor-content-store', 'data'),
    Input('editor-interval', 'n_intervals')
)


# Callback to update editor store when content changes
@callback(
    Output('editor_store', 'data'),
    Input('editor-content-store', 'data'),
    prevent_initial_call=False
)
def update_editor_store(editor_data):
    """Update the store when editor content changes"""
    if not editor_data or editor_data == 'Start typing or @mention someone...':
        return {
            'html': 'Start typing or @mention someone...',
            'text': '',
            'mentions': [],
            'isEmpty': True,
            'json': {}
        }

    editor_content = str(editor_data)

    # Extract plain text from HTML content
    text = re.sub(r'<[^>]+>', '', editor_content)
    mentions = []
    # Remove extra whitespace for easier matching
    normalized_text = re.sub(r'\s+', ' ', text.lower())
    for suggestion in SUGGESTIONS:
        # Build a regex that matches @ followed by the suggestion label, allowing for any whitespace between words
        label_words = suggestion['label'].lower().split()
        pattern = r'@\s*' + r'\s+'.join(map(re.escape, label_words))
        match = re.search(pattern, normalized_text)
        if match:
            if not any(m['id'] == suggestion['id'] for m in mentions):
                mentions.append({
                    'id': suggestion['id'],
                    'label': suggestion['label']
                })


    return {
        'html': editor_content,
        'text': text.strip(),
        'mentions': mentions,
        'isEmpty': len(text.strip()) == 0,
        'json': {}
    }


# Callback to update Detected Mentions panel
@callback(
    Output('mentions-output', 'children'),
    Input('editor_store', 'data')
)
def update_mentions_output(store_data):
    if not store_data:
        return 'No mentions detected yet. Try typing @ in the editor.'
    mentions = store_data.get('mentions', [])
    if not mentions:
        return 'No mentions detected yet. Try typing @ in the editor.'
    mention_items = []
    for i, mention in enumerate(mentions):
        mention_items.append(
            html.Div([
                html.Span(
                    f"@{mention.get('label', 'Unknown')}",
                    style={
                        'backgroundColor': '#dbeafe',
                        'color': '#0c4a6e',
                        'padding': '4px 8px',
                        'borderRadius': '3px',
                        'fontWeight': '500',
                        'marginRight': '8px',
                        'display': 'inline-block'
                    }
                ),
                html.Span(
                    f"(ID: {mention.get('id', 'N/A')})",
                    style={'color': '#6b7280', 'fontSize': '12px'}
                )
            ], style={'marginBottom': '8px'})
        )
    return html.Div(mention_items) if mention_items else 'No mentions detected yet. Try typing @ in the editor.'


# Callback to update content info
@callback(
    Output('content-info', 'children'),
    Input('editor_store', 'data')
)
def update_content_info(store_data):
    """Display content statistics"""
    if not store_data:
        return 'No data'
    
    text = store_data.get('text', '')
    mentions = store_data.get('mentions', [])
    is_empty = store_data.get('isEmpty', True)
    
    char_count = len(text)
    word_count = len(text.split()) if text.strip() else 0
    mention_count = len(mentions)
    
    return [
        html.Div(f'Character count: {char_count}', style={'marginBottom': '8px'}),
        html.Div(f'Word count: {word_count}', style={'marginBottom': '8px'}),
        html.Div(f'Is empty: {"Yes" if is_empty else "No"}', style={'marginBottom': '8px'}),
        html.Div(f'Mention count: {mention_count}')
    ]


# Callback to update raw data display
@callback(
    Output('raw-data', 'children'),
    Input('editor_store', 'data')
)
def update_raw_data(store_data):
    """Display raw JSON data from editor"""
    if not store_data:
        return '{}'
    
    return json.dumps(store_data, indent=2)




if __name__ == '__main__':
    print("Starting TiptapMention Demo App...")
    print("Open your browser to http://localhost:8050")
    app.run_server(debug=True, host='0.0.0.0', port=8050)
