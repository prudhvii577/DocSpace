'use strict';
const dialog = document.getElementById('share-dialog');
if (dialog) {
  const openButton = document.getElementById('share-open');
  openButton.addEventListener('click', async () => {
    const editor = window.docspaceEditor;
    if (!editor) return;
    if (editor.hasUnsavedChanges() && !(await editor.save())) return;
    dialog.showModal();
  });
  document.getElementById('share-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    if (event.target === dialog) {
      const rect = dialog.getBoundingClientRect();
      if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
    }
  });
}
