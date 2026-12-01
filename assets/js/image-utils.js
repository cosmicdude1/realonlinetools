/**
 * /assets/js/image-utils.js
 * Shared utilities for all Image Tools
 */

const ImageUtils = {
  // Common File Reader
  readFile: (file) => {
    return new Promise((resolve, reject) => {
      const reader = new FileReader();
      reader.onload = (e) => {
        const img = new Image();
        img.onload = () => resolve(img);
        img.onerror = reject;
        img.src = e.target.result;
      };
      reader.onerror = reject;
      reader.readAsDataURL(file);
    });
  },

  // ZIP Export Helper
  exportZip: async (blobMap, zipName = 'processed-images.zip') => {
    const zip = new JSZip();
    for (const [name, blob] of Object.entries(blobMap)) {
      zip.file(name, blob);
    }
    const content = await zip.generateAsync({ type: 'blob' });
    const url = URL.createObjectURL(content);
    const a = document.createElement('a');
    a.href = url;
    a.download = zipName;
    a.click();
    URL.revokeObjectURL(url);
  },

  // Setup Canvas
  createCanvas: (width, height) => {
    const canvas = document.createElement('canvas');
    canvas.width = width;
    canvas.height = height;
    return canvas;
  }
};

/**
 * Unified UI Handling for all image tools
 */
const ImageUI = {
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

  showWorkspace: (count) => {
    const dropZone = document.getElementById('drop-zone');
    const workspace = document.getElementById('workspace');
    const fileStatus = document.getElementById('file-status');
    
    if (dropZone) dropZone.style.display = 'none';
    if (workspace) workspace.style.display = 'block';
    if (fileStatus) fileStatus.textContent = `${count} file(s) ready to process`;
  }
}