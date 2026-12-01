/**
 * /assets/js/pdf-utils.js
 * Shared UI and Utilities for the PDF Studio
 */
const PdfUI = {
  initDropZone: (callback) => {
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');

    if (!dropZone || !fileInput) return;

    dropZone.addEventListener('click', () => fileInput.click());
    fileInput.addEventListener('change', (e) => callback(e.target.files));
    
    dropZone.addEventListener('dragover', (e) => { 
      e.preventDefault(); 
      dropZone.style.borderColor = 'var(--accent)'; 
    });
    
    dropZone.addEventListener('dragleave', () => { 
      dropZone.style.borderColor = 'rgba(255, 255, 255, 0.2)'; 
    });
    
    dropZone.addEventListener('drop', (e) => {
      e.preventDefault();
      dropZone.style.borderColor = 'rgba(255, 255, 255, 0.2)';
      callback(e.dataTransfer.files);
    });
  },

  showWorkspace: () => {
    const dropZone = document.getElementById('drop-zone');
    const workspace = document.getElementById('workspace');
    if (dropZone) dropZone.style.display = 'none';
    if (workspace) workspace.style.display = 'block';
  }
};