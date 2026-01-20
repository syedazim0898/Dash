import React from 'react';
import ReactDOM from 'react-dom';
import TiptapMention from './TiptapMention';

// Register the component with Dash
if (window.dash_clientside) {
  window.dash_clientside = window.dash_clientside || {};
}

// Export the component for use in Dash
if (typeof window !== 'undefined') {
  window.dash_tiptap_mention = {
    TiptapMention: TiptapMention
  };
}

export default TiptapMention;
