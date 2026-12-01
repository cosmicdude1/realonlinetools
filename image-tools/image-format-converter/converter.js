ImageUI.initDropZone(async (files) => {
  ImageUI.showWorkspace(files.length);
  
  const btn = document.getElementById('btn-process');
  btn.onclick = async () => {
    btn.textContent = 'Converting...';
    btn.disabled = true;

    const format = document.getElementById('format-select').value;
    const zipMap = {};
    
    for (const file of files) {
      const img = await ImageUtils.readFile(file);
      const canvas = ImageUtils.createCanvas(img.width, img.height);
      canvas.getContext('2d').drawImage(img, 0, 0);
      
      const blob = await new Promise(r => canvas.toBlob(r, format));
      const ext = format.split('/')[1].replace('jpeg', 'jpg');
      zipMap[`converted-${file.name.split('.')[0]}.${ext}`] = blob;
    }
    
    await ImageUtils.exportZip(zipMap);
    btn.textContent = 'Convert & Download';
    btn.disabled = false;
  };
});