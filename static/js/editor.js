'use strict';

// The editor manages its own state. Django owns authorization and persistence.
const shell = document.getElementById('editor-shell');
const titleInput = document.getElementById('document-title');
const saveButton = document.getElementById('save-button');
const statusText = document.getElementById('save-status');
const wordCount = document.getElementById('word-count');
const csrfToken = document.querySelector('#csrf-form input[name="csrfmiddlewaretoken"]').value;

function setStatus(message, state = '') {
  statusText.textContent = message;
  statusText.dataset.state = state;
}

function initEditor() {
  if (!window.Quill) {
    setStatus('Editor unavailable', 'error');
    document.getElementById('editor').textContent = 'The editor could not load. Check your internet connection and refresh.';
    titleInput.disabled = true;
    return;
  }
  let quill;
  try {
    quill = new Quill('#editor', {
      theme: 'snow',
      modules: { toolbar: '#toolbar' },
      formats: ['bold', 'italic', 'underline', 'header', 'list'],
      placeholder: 'Start writing here…',
    });
    quill.setContents(JSON.parse(document.getElementById('document-content').textContent));
  } catch (error) {
    setStatus('Could not open document', 'error');
    titleInput.disabled = true;
    return;
  }
  const editable = document.querySelector('#editor .ql-editor');
  editable.setAttribute('aria-label', 'Document content');
  editable.setAttribute('role', 'textbox');
  editable.setAttribute('aria-multiline', 'true');
  let dirty = false;
  let saving = false;
  let revision = 0;

  function updateWordCount() {
    const text = quill.getText().trim();
    const count = text ? text.split(/\s+/).length : 0;
    wordCount.textContent = `${count} ${count === 1 ? 'word' : 'words'}`;
  }
  function markDirty() {
    dirty = true;
    revision += 1;
    if (!saving) setStatus('Unsaved changes', 'dirty');
    updateWordCount();
  }
  async function save() {
    if (saving) return false;
    const title = titleInput.value.trim();
    if (!title || title.length > 160) {
      setStatus('Enter a valid document title', 'error');
      titleInput.focus();
      return false;
    }
    saving = true;
    saveButton.disabled = true;
    const savedRevision = revision;
    setStatus('Saving…');
    try {
      const response = await fetch(shell.dataset.saveUrl, {
        method: 'POST',
        credentials: 'same-origin',
        headers: { 'Content-Type': 'application/json', 'X-CSRFToken': csrfToken },
        body: JSON.stringify({ title, content: quill.getContents() }),
      });
      if (response.redirected) throw new Error('Session expired. Sign in again in another tab, then retry.');
      const data = await response.json().catch(() => ({}));
      if (!response.ok || !data.ok) throw new Error(data.error || 'Unable to save. Check your access and connection.');
      if (revision === savedRevision) {
        dirty = false;
        titleInput.value = data.title;
        document.title = `${data.title} | DocSpace`;
        setStatus('Saved', 'saved');
      } else {
        setStatus('Unsaved changes', 'dirty');
      }
      return !dirty;
    } catch (error) {
      setStatus(error.message || 'Save failed. Try again.', 'error');
      return false;
    } finally {
      saving = false;
      saveButton.disabled = false;
    }
  }
  quill.on('text-change', markDirty);
  titleInput.addEventListener('input', markDirty);
  saveButton.addEventListener('click', save);
  document.addEventListener('keydown', event => {
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 's') {
      event.preventDefault();
      save();
    }
  });
  window.addEventListener('beforeunload', event => {
    if (dirty || saving) { event.preventDefault(); event.returnValue = ''; }
  });
  // Other scripts may request a save before navigating away.
  window.docspaceEditor = { save, hasUnsavedChanges: () => dirty || saving };
  saveButton.disabled = false;
  updateWordCount();
}
initEditor();
