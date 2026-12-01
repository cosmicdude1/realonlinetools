let cropper;

// Initialize the file drop zone
ImageUI.initDropZone(async (files) => {
  const file = files[0];
  const imageElement = document.getElementById('image-to-crop');
  
  ImageUI.showWorkspace(1);
  
  const reader = new FileReader();
  reader.onload = (e) => {
    imageElement.src = e.target.result;
    
    // Destroy existing cropper if re-uploading
    if (cropper) cropper.destroy();
    
    cropper = new Cropper(imageElement, {
      viewMode: 1,
      dragMode: 'crop',
      aspectRatio: NaN, // Default to freeform
      autoCropArea: 0.8,
    });
  };
  reader.readAsDataURL(file);
});

// CRITICAL: Attach to window so HTML onclick can find it
window.setRatio = function(ratio, btn) {
  if (cropper) {
    cropper.setAspectRatio(ratio);
    
    // UI Effect: Update button states
    document.querySelectorAll('.btn-preset').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
  }
};

document.getElementById('btn-process').onclick = () => {
  if (!cropper) return;
  const canvas = cropper.getCroppedCanvas();
  canvas.toBlob((blob) => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'cropped-image.png';
    a.click();
  }, 'image/png');
};