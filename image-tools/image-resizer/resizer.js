ImageUI.initDropZone(async (files) => {
  const file = files[0];
  ImageUI.showWorkspace(1); // Standardized UI call
  
  document.getElementById('btn-process').onclick = async () => {
    const width = document.getElementById('width').value;
    const height = document.getElementById('height').value;
    
    const img = await ImageUtils.readFile(file);
    const canvas = ImageUtils.createCanvas(width || img.width, height || img.height);
    
    canvas.getContext('2d').drawImage(img, 0, 0, canvas.width, canvas.height);
    
    canvas.toBlob((blob) => {
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = `resized-${file.name}`;
      a.click();
    }, file.type);
  };
});