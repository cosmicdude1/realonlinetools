let selectedFiles = [];

const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const workspace = document.getElementById('workspace');
const fileList = document.getElementById('file-list');

dropZone.onclick = () => fileInput.click();
fileInput.onchange = (e) => handleFiles(e.target.files);

function handleFiles(files) {
  selectedFiles = Array.from(files);
  dropZone.style.display = 'none';
  workspace.style.display = 'block';
  fileList.innerHTML = selectedFiles.map(f => `<div>📄 ${f.name}</div>`).join('');
}

document.getElementById('btn-process').onclick = async () => {
  const btn = document.getElementById('btn-process');
  btn.textContent = 'Merging...';
  btn.disabled = true;

  try {
    const mergedBlob = await PDFUtils.mergePDFs(selectedFiles);
    const url = URL.createObjectURL(mergedBlob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'merged.pdf';
    a.click();
    btn.textContent = 'Merge Complete!';
  } catch (err) {
    alert("Error merging PDFs. Please ensure they are valid.");
    btn.textContent = 'Merge & Download';
    btn.disabled = false;
  }
};