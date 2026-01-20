import React, { useCallback, useRef, useState, useEffect } from 'react';
import { useEditor, EditorContent } from '@tiptap/react';
import StarterKit from '@tiptap/starter-kit';
import Mention from '@tiptap/extension-mention';
import './TiptapMention.css';

// Suggestion component for mentions
const MentionList = React.forwardRef(({ items, command }, ref) => {
  const [selectedIndex, setSelectedIndex] = useState(0);

  useEffect(() => {
    setSelectedIndex(0);
  }, [items]);

  const selectItem = useCallback(
    (index) => {
      const item = items[index];
      if (item) {
        command({ id: item.id, label: item.label });
      }
    },
    [command, items]
  );

  React.useImperativeHandle(ref, () => ({
    onKeyDown: ({ event }) => {
      if (event.key === 'ArrowUp') {
        setSelectedIndex((selectedIndex + items.length - 1) % items.length);
        return true;
      }

      if (event.key === 'ArrowDown') {
        setSelectedIndex((selectedIndex + 1) % items.length);
        return true;
      }

      if (event.key === 'Enter') {
        selectItem(selectedIndex);
        return true;
      }

      return false;
    },
  }));

  if (!items.length) {
    return <div className="mention-list-empty">No results</div>;
  }

  return (
    <div className="mention-list">
      {items.map((item, index) => (
        <button
          key={`${item.id}`}
          onClick={() => selectItem(index)}
          className={`mention-list-item ${index === selectedIndex ? 'is-selected' : ''}`}
        >
          {item.label}
        </button>
      ))}
    </div>
  );
});

MentionList.displayName = 'MentionList';

// Component props
const TiptapMention = ({
  id,
  content = '',
  suggestions = [],
  onUpdate = null,
  onMention = null,
  className = '',
  placeholder = 'Start typing or @mention someone...',
  editable = true
}) => {
  const mentionListRef = useRef();
  const [mentions, setMentions] = useState([]);

  const getMentionSuggestions = useCallback(
    ({ query }) => {
      if (!query || query.length === 0) {
        return suggestions;
      }

      return suggestions.filter((item) =>
        item.label.toLowerCase().startsWith(query.toLowerCase())
      );
    },
    [suggestions]
  );

  const editor = useEditor(
    {
      extensions: [
        StarterKit.configure({
          history: {
            depth: 100,
          },
        }),
        Mention.configure({
          HTMLAttributes: {
            class: 'mention',
          },
          suggestion: {
            items: getMentionSuggestions,
            render: () => {
              let component;
              let popup;

              return {
                onStart: (props) => {
                  component = new MentionList();
                  popup = document.createElement('div');
                  popup.className = 'mention-popup';
                  document.body.appendChild(popup);

                  // Create a portal-like div for the mention list
                  const listContainer = document.createElement('div');
                  popup.appendChild(listContainer);

                  // Simple positioning
                  const editorElement = document.querySelector(`[data-editor-id="${id}"]`);
                  if (editorElement) {
                    const rect = editorElement.getBoundingClientRect();
                    popup.style.position = 'absolute';
                    popup.style.top = rect.top + window.scrollY + 'px';
                    popup.style.left = rect.left + window.scrollX + 'px';
                  }
                },

                onUpdate: (props) => {
                  if (!popup) return;

                  const items = getMentionSuggestions({ query: props.query });
                  if (items.length === 0) {
                    if (popup.parentElement) {
                      popup.parentElement.removeChild(popup);
                      popup = null;
                    }
                  }
                },

                onKeyDown: (props) => {
                  if (props.event.key === 'Escape') {
                    if (popup && popup.parentElement) {
                      popup.parentElement.removeChild(popup);
                      popup = null;
                    }
                    return true;
                  }
                },

                onExit: () => {
                  if (popup && popup.parentElement) {
                    popup.parentElement.removeChild(popup);
                    popup = null;
                  }
                },
              };
            },
          },
        }),
      ],
      content: content,
      editable: editable,
      onUpdate: ({ editor }) => {
        const html = editor.getHTML();
        const json = editor.getJSON();
        
        // Track mentions in the content
        const mentionMatches = html.match(/data-mention-id="([^"]*)"[^>]*>@(\w+)/g) || [];
        const newMentions = mentionMatches.map((match) => {
          const idMatch = match.match(/data-mention-id="([^"]*)"/);
          const labelMatch = match.match(/>@(\w+)/);
          return {
            id: idMatch ? idMatch[1] : '',
            label: labelMatch ? labelMatch[1] : ''
          };
        });

        setMentions(newMentions);

        // Call onUpdate if provided
        if (onUpdate) {
          onUpdate({
            html,
            json,
            text: editor.getText(),
            mentions: newMentions,
            isEmpty: editor.isEmpty
          });
        }
      },
    },
    [id, content, suggestions, onUpdate, editable, getMentionSuggestions]
  );

  // Expose editor methods for Dash integration
  useEffect(() => {
    if (editor && typeof window !== 'undefined') {
      window[`editor_${id}`] = editor;
    }
  }, [editor, id]);

  return (
    <div 
      data-editor-id={id}
      className={`tiptap-mention-wrapper ${className}`}
    >
      <div className="editor-container">
        <EditorContent 
          editor={editor} 
          className="editor-content"
          placeholder={placeholder}
        />
      </div>
    </div>
  );
};

export default TiptapMention;
