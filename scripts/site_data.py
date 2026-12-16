"""Single source of truth for every tool page on RealOnlineTools.

Used by scripts/build_seo.py to generate: related-tools rows, WebApplication
JSON-LD, the sitewide search index, the homepage A-Z directory, category
ItemList schema, long-tail landing pages and sitemap.xml.

Field reference
  path     URL path (trailing slash) == folder on disk
  name     Display name (also used in search + related cards)
  short    One-line card description (<= ~70 chars)
  cat      image | pdf | text | calc
  group    sub-group used for default related tools
  kw       extra search keywords (space separated)
  appcat   schema.org applicationCategory
  title    optional replacement <title> (<= 60 chars incl. brand)
  desc     optional replacement meta description (120-160 chars)
  h1       optional replacement H1 text (must contain the primary keyword)
  related  optional explicit list of related tool paths
  guide    optional HTML for the in-depth "guide" section (genuine content)
"""

SITE = "https://realonlinetools.com"
BRAND = "RealOnlineTools"

CATEGORIES = {
    "image": {"name": "Image Tools", "path": "/image-tools/"},
    "pdf": {"name": "PDF Tools", "path": "/pdf-tools/"},
    "text": {"name": "Text Tools", "path": "/text-tools/"},
    "calc": {"name": "Calculators", "path": "/calculators/"},
}

TOOLS = [
    # ------------------------------------------------------------------ IMAGE
    {
        "path": "/image-tools/image-compressor/", "name": "Image Compressor",
        "short": "Compress JPG, PNG & WebP to an exact KB size, in bulk.",
        "cat": "image", "group": "image", "appcat": "MultimediaApplication",
        "kw": "compress reduce image size photo kb jpg jpeg png webp 20kb 50kb 100kb 200kb optimizer",
        "title": "Compress Image to 20KB, 50KB, 100KB Online Free | RealOnlineTools",
        "desc": "Compress JPG, PNG and WebP images to an exact size like 20KB, 50KB or 100KB. Bulk compress photos in your browser. No uploads, no sign-up, free.",
        "h1": "Image Compressor — Reduce Photo Size to Any KB",
        "related": ["/image-tools/image-resizer/", "/image-tools/image-format-converter/", "/image-tools/image-cropper/", "/pdf-tools/pdf-compressor/"],
    },
    {
        "path": "/image-tools/image-resizer/", "name": "Image Resizer",
        "short": "Resize images to exact pixel dimensions.",
        "cat": "image", "group": "image", "appcat": "MultimediaApplication",
        "kw": "resize image pixels dimensions width height 512x512 1080x1080 1920x1080 scale photo crop to fill",
        "title": "Image Resizer — Resize Photos to Exact Pixels | RealOnlineTools",
        "desc": "Resize images to exact pixel sizes like 512×512, 1080×1080 or 1920×1080. Keep aspect ratio, crop to fill or pad to fit. Free, private, no uploads.",
        "related": ["/image-tools/image-compressor/", "/image-tools/image-cropper/", "/image-tools/image-format-converter/", "/image-tools/favicon-generator/"],
    },
    {
        "path": "/image-tools/image-format-converter/", "name": "Image Format Converter",
        "short": "Convert between JPG, PNG and WebP instantly.",
        "cat": "image", "group": "image", "appcat": "MultimediaApplication",
        "kw": "convert png to jpg jpg to png webp to jpg jpg to webp image converter format",
        "title": "Convert PNG to JPG, JPG to WebP & More Free | RealOnlineTools",
        "desc": "Convert images between JPG, PNG and WebP formats in your browser. Batch convert photos instantly with no uploads, no watermarks and no sign-up.",
        "h1": "Image Format Converter (JPG, PNG, WebP)",
        "related": ["/image-tools/image-compressor/", "/image-tools/image-resizer/", "/image-tools/favicon-generator/", "/pdf-tools/pdf-to-images/"],
    },
    {
        "path": "/image-tools/image-cropper/", "name": "Image Cropper",
        "short": "Crop photos to 1:1, 16:9, 4:5, custom ratios or a circle.",
        "cat": "image", "group": "image", "appcat": "MultimediaApplication",
        "kw": "crop image photo aspect ratio square 1:1 16:9 instagram 4:5 cut circle crop round profile picture",
        "title": "Crop Image Online — Square, Circle, 16:9 & 4:5 | RealOnlineTools",
        "desc": "Crop images online to square 1:1, a circle, 16:9, 4:3, 9:16, 4:5 or a free-form area. Circle crops export as transparent PNG. Private, no uploads.",
        "related": ["/image-tools/image-resizer/", "/image-tools/image-compressor/", "/image-tools/image-format-converter/", "/image-tools/exif-remover/"],
    },
    {
        "path": "/image-tools/exif-remover/", "name": "EXIF Remover",
        "short": "Strip GPS location & camera metadata from photos.",
        "cat": "image", "group": "image", "appcat": "SecurityApplication",
        "kw": "exif remove metadata gps location photo privacy strip camera data",
        "related": ["/image-tools/image-compressor/", "/image-tools/image-cropper/", "/image-tools/image-format-converter/", "/pdf-tools/pdf-watermark/"],
        "guide": """
<h2>How to remove EXIF data from a photo</h2>
<ol>
<li>Drop a JPG, PNG or WebP image onto the upload area.</li>
<li>The tool redraws the pixels onto a fresh canvas — metadata blocks are not copied.</li>
<li>Click <strong>Strip Metadata &amp; Download</strong> to save the clean copy.</li>
</ol>
<h2>What EXIF metadata can reveal</h2>
<p>Phone cameras silently embed a surprising amount of information in every photo: the exact GPS coordinates where it was taken, the date and time to the second, the device make and model, lens settings and sometimes the phone's software version. Post that photo on a marketplace listing or forum and anyone who downloads the original file can read your home location with a free EXIF viewer.</p>
<p>Many large social networks strip this data on upload, but email attachments, cloud-share links, messaging apps in "document" mode, blogs and classified sites often keep it intact. Cleaning photos before you share them is the simplest way to avoid leaking where you live or work.</p>
<h2>Why on-device cleaning matters</h2>
<p>Ironically, most "remove metadata" websites ask you to upload the very photo you are trying to protect. Here the image is decoded and re-encoded entirely inside your browser, so the original — and its GPS tag — never reaches any server.</p>
""",
    },
    {
        "path": "/image-tools/favicon-generator/", "name": "Favicon Generator",
        "short": "Turn any image into a multi-size .ico favicon.",
        "cat": "image", "group": "image", "appcat": "DeveloperApplication",
        "kw": "favicon ico generator png to ico website icon 16x16 32x32",
        "title": "Favicon Generator — PNG to ICO (16, 32, 48px) | RealOnlineTools",
        "related": ["/image-tools/image-resizer/", "/image-tools/image-format-converter/", "/image-tools/image-cropper/", "/image-tools/image-compressor/"],
        "guide": """
<h2>How to make a favicon from an image</h2>
<ol>
<li>Upload a square logo or icon — PNG with a transparent background works best.</li>
<li>The generator scales it down into the standard favicon sizes and packs them into a single <code>.ico</code> file.</li>
<li>Download <code>favicon.ico</code> and place it in the root folder of your website.</li>
</ol>
<h2>Adding the favicon to your site</h2>
<p>Browsers automatically request <code>/favicon.ico</code> from your domain root, so simply uploading the file there is often enough. For explicit control, add this line inside your page's <code>&lt;head&gt;</code>:</p>
<p><code>&lt;link rel="icon" href="/favicon.ico" sizes="any"&gt;</code></p>
<h2>Design tips for small icons</h2>
<ul>
<li><strong>Simplify.</strong> At 16×16 pixels, text and thin lines turn to mush. Use a single bold letter or symbol.</li>
<li><strong>Start square.</strong> Crop your logo to 1:1 first with the <a href="/image-tools/image-cropper/">Image Cropper</a> so nothing gets squashed.</li>
<li><strong>Check contrast.</strong> Your icon will sit on both light and dark browser tabs — test it against both.</li>
</ul>
""",
    },
    # -------------------------------------------------------------------- PDF
    {
        "path": "/pdf-tools/pdf-merger/", "name": "PDF Merger",
        "short": "Combine multiple PDFs into one file.",
        "cat": "pdf", "group": "pdf", "appcat": "BusinessApplication",
        "kw": "merge pdf combine join pdf files together",
        "related": ["/pdf-tools/pdf-splitter/", "/pdf-tools/pdf-compressor/", "/pdf-tools/text-to-pdf/", "/pdf-tools/pdf-watermark/"],
    },
    {
        "path": "/pdf-tools/jpg-to-pdf/", "name": "JPG to PDF",
        "short": "Convert photos (JPG, PNG, WebP) into one PDF.",
        "cat": "pdf", "group": "pdf", "appcat": "BusinessApplication",
        "kw": "jpg to pdf photo to pdf image to pdf png to pdf convert pictures scan documents combine images into pdf",
        "related": ["/pdf-tools/pdf-compressor/", "/pdf-tools/pdf-merger/", "/image-tools/image-compressor/", "/pdf-tools/pdf-to-images/"],
        "guide": """
<h2>How to convert JPG to PDF</h2>
<ol>
<li>Click the box above or drag in your photos. You can pick several images at once, or paste a screenshot with Ctrl+V.</li>
<li>Put the pages in order with the ↑ and ↓ buttons. Use <strong>+ Add more images</strong> for photos from another folder.</li>
<li>Choose a page size. <strong>A4</strong> and <strong>US Letter</strong> print cleanly; <strong>Same as image</strong> makes each page exactly the size of its photo.</li>
<li>Click <strong>Create PDF</strong>. The file downloads as <code>images.pdf</code> and its size is shown under the button.</li>
</ol>
<h2>Getting a small PDF for upload forms</h2>
<p>Phone photos are often 3–5 MB each, so a five-page PDF can easily exceed an upload limit. Set <strong>Image quality</strong> to <strong>Smaller file</strong>: each photo is scaled to at most 1600 px on its longest side and recompressed, which usually keeps printed text readable. If the PDF is still too big, run it through the <a href="/pdf-tools/pdf-compressor/">PDF Compressor</a>, or shrink single photos with the <a href="/image-tools/image-compressor/">Image Compressor</a> first.</p>
<h2>Tips for scanning documents with your phone</h2>
<ul>
<li>Photograph pages flat, in daylight, from directly above, so the text is not skewed.</li>
<li>Crop away the table and your fingers with the <a href="/image-tools/image-cropper/">Image Cropper</a> before converting.</li>
<li>Choose <strong>Auto</strong> orientation so landscape photos get landscape pages instead of being shrunk onto a portrait sheet.</li>
</ul>
""",
    },
    {
        "path": "/pdf-tools/pdf-splitter/", "name": "PDF Splitter",
        "short": "Extract pages or page ranges from a PDF.",
        "cat": "pdf", "group": "pdf", "appcat": "BusinessApplication",
        "kw": "split pdf extract pages separate pdf page range",
        "related": ["/pdf-tools/pdf-merger/", "/pdf-tools/pdf-to-images/", "/pdf-tools/pdf-compressor/", "/pdf-tools/pdf-to-text/"],
    },
    {
        "path": "/pdf-tools/pdf-compressor/", "name": "PDF Compressor",
        "short": "Shrink PDF file size for email and uploads.",
        "cat": "pdf", "group": "pdf", "appcat": "BusinessApplication",
        "kw": "compress pdf reduce pdf size shrink pdf kb mb",
        "related": ["/pdf-tools/pdf-merger/", "/pdf-tools/pdf-splitter/", "/image-tools/image-compressor/", "/pdf-tools/pdf-to-images/"],
        "guide": """
<h2>How to compress a PDF</h2>
<ol>
<li>Select or drop your PDF onto the tool.</li>
<li>The document is re-saved in your browser with its internal structure optimised — unused objects and redundant data are dropped.</li>
<li>Click <strong>Optimize &amp; Download</strong> and compare the new size with the original.</li>
</ol>
<h2>What results to expect</h2>
<p>PDF size savings depend heavily on what is inside the file. Documents that were generated by office software, exported repeatedly, or merged from several sources often contain duplicated fonts and leftover objects, and shrink noticeably. PDFs that are mostly high-resolution scanned photos are already dominated by image data, so structural optimisation alone may save little.</p>
<h2>Tips when a portal rejects your PDF</h2>
<ul>
<li><strong>Scanned documents:</strong> rescan at 150–200 DPI instead of 600 DPI — that is usually plenty for text.</li>
<li><strong>Too many pages?</strong> Use the <a href="/pdf-tools/pdf-splitter/">PDF Splitter</a> to upload only the pages that are actually required.</li>
<li><strong>Photos inside the PDF:</strong> compress the images first with the <a href="/image-tools/image-compressor/">Image Compressor</a>, then rebuild the document.</li>
</ul>
<p>Because nothing is uploaded, it is safe to use on bank statements, ID documents and contracts.</p>
""",
    },
    {
        "path": "/pdf-tools/pdf-to-images/", "name": "PDF to Images",
        "short": "Convert every PDF page to a PNG image (ZIP).",
        "cat": "pdf", "group": "pdf", "appcat": "BusinessApplication",
        "kw": "pdf to jpg pdf to png convert pdf pages to images",
        "title": "PDF to Image — Convert PDF Pages to PNG Free | RealOnlineTools",
        "related": ["/pdf-tools/pdf-splitter/", "/pdf-tools/pdf-to-text/", "/image-tools/image-compressor/", "/image-tools/image-format-converter/"],
        "guide": """
<h2>How to convert a PDF to images</h2>
<ol>
<li>Drop a PDF file onto the converter.</li>
<li>Each page is rendered in your browser using the same engine Firefox uses to display PDFs.</li>
<li>Click <strong>Extract All to ZIP</strong> to download every page as a separate image.</li>
</ol>
<h2>When converting pages to images helps</h2>
<ul>
<li><strong>Sharing on social media or chat</strong>, where PDFs can't be previewed inline.</li>
<li><strong>Adding a page to a presentation</strong> or document as a picture.</li>
<li><strong>Uploading to forms that only accept JPG/PNG</strong> — pair this tool with the <a href="/image-tools/image-format-converter/">Format Converter</a> and <a href="/image-tools/image-compressor/">Image Compressor</a> to hit the required type and size.</li>
<li><strong>Creating thumbnails</strong> of reports or e-books.</li>
</ul>
<h2>Need just one page?</h2>
<p>For a long document, first pull out the pages you need with the <a href="/pdf-tools/pdf-splitter/">PDF Splitter</a>, then convert the smaller file. Rendering fewer pages is faster and keeps the ZIP small.</p>
""",
    },
    {
        "path": "/pdf-tools/pdf-to-text/", "name": "PDF to Text",
        "short": "Extract selectable text from PDF documents.",
        "cat": "pdf", "group": "pdf", "appcat": "BusinessApplication",
        "kw": "pdf to text extract text copy text from pdf txt",
        "title": "PDF to Text Converter — Extract Text Free | RealOnlineTools",
        "desc": "Extract text from PDF files in your browser and copy or download it as plain text. Works on digital PDFs, keeps your documents private, free.",
        "related": ["/pdf-tools/pdf-to-images/", "/text-tools/text-cleaner/", "/text-tools/word-counter/", "/pdf-tools/pdf-splitter/"],
        "guide": """
<h2>How to extract text from a PDF</h2>
<ol>
<li>Upload your PDF.</li>
<li>Click <strong>Extract Text</strong> — the text layer of every page is read in your browser.</li>
<li>Copy the result or paste it into another tool for editing.</li>
</ol>
<h2>Digital PDFs vs scanned PDFs</h2>
<p>This tool reads the text layer that already exists inside the PDF. Documents exported from Word, Google Docs, invoicing software or a browser's "Save as PDF" all have one, and extraction is instant and accurate.</p>
<p>A scanned page, however, is just a photograph of paper — there are no characters stored in it, only pixels. If extraction returns nothing for a page, it is almost certainly a scan and would need OCR (optical character recognition) software instead.</p>
<h2>Cleaning up extracted text</h2>
<p>PDFs place text by line, so copied paragraphs often contain hard line breaks in the middle of sentences and doubled spaces. Paste the output into the <a href="/text-tools/text-cleaner/">Text Cleaner</a> to join broken lines and remove extra whitespace, then check its length with the <a href="/text-tools/word-counter/">Word Counter</a>.</p>
""",
    },
    {
        "path": "/pdf-tools/pdf-watermark/", "name": "PDF Watermark",
        "short": "Stamp a text watermark across every PDF page.",
        "cat": "pdf", "group": "pdf", "appcat": "BusinessApplication",
        "kw": "watermark pdf add text stamp confidential draft",
        "title": "Add Watermark to PDF Online Free (Text) | RealOnlineTools",
        "desc": "Add a text watermark such as CONFIDENTIAL or DRAFT to every page of a PDF. Choose a colour style and download instantly. Private, in-browser, free.",
        "related": ["/pdf-tools/pdf-merger/", "/pdf-tools/pdf-compressor/", "/pdf-tools/text-to-pdf/", "/image-tools/exif-remover/"],
        "guide": """
<h2>How to watermark a PDF</h2>
<ol>
<li>Upload the PDF you want to protect.</li>
<li>Type your watermark text — for example <em>CONFIDENTIAL</em>, <em>DRAFT</em>, <em>SAMPLE</em> or your company name.</li>
<li>Pick a colour style (subtle gray, urgent red or professional blue).</li>
<li>Click <strong>Stamp &amp; Download</strong>. The text is drawn onto every page.</li>
</ol>
<h2>Good uses for a watermark</h2>
<ul>
<li><strong>Sharing ID copies:</strong> stamp "Only for KYC at &lt;company&gt; — date" across a copy of an ID card or passport so it can't be reused elsewhere.</li>
<li><strong>Drafts:</strong> mark unfinished contracts or reports so nobody mistakes them for final versions.</li>
<li><strong>Portfolios and samples:</strong> show your work to a client without handing over a clean, reusable file.</li>
</ul>
<h2>Choosing the right style</h2>
<p>A light gray watermark keeps the document readable while still being obvious in a screenshot or print. Use red for strong warnings like "VOID" or "NOT FOR DISTRIBUTION". Keep text short — one to three words reads best when stretched diagonally across a page.</p>
""",
    },
    {
        "path": "/pdf-tools/text-to-pdf/", "name": "Text to PDF Editor",
        "short": "Write rich text and export a formatted PDF.",
        "cat": "pdf", "group": "pdf", "appcat": "BusinessApplication",
        "kw": "text to pdf create pdf write document editor word to pdf",
        "title": "Text to PDF — Create PDF Documents Online Free | RealOnlineTools",
        "h1": "Text to PDF Editor",
        "related": ["/pdf-tools/pdf-merger/", "/pdf-tools/pdf-watermark/", "/text-tools/word-counter/", "/text-tools/case-converter/"],
    },
    # ------------------------------------------------------------------- TEXT
    {
        "path": "/text-tools/word-counter/", "name": "Word Counter",
        "short": "Count words, characters, sentences & reading time.",
        "cat": "text", "group": "text", "appcat": "UtilitiesApplication",
        "kw": "word count character count letters sentences paragraphs reading time essay",
        "title": "Word Counter — Count Words & Characters Free | RealOnlineTools",
        "desc": "Free online word counter. Count words, characters, sentences, paragraphs and reading time as you type. Private and instant.",
        "h1": "Word Counter & Character Counter",
        "related": ["/text-tools/case-converter/", "/text-tools/text-cleaner/", "/text-tools/text-diff/", "/pdf-tools/text-to-pdf/"],
        "guide": """
<h2>How to count words online</h2>
<ol>
<li>Type or paste your text into the box above.</li>
<li>Word, character, sentence and paragraph counts update live as you type.</li>
<li>Use <strong>Copy Text</strong> to grab the final version, or <strong>Clear All</strong> to start over.</li>
</ol>
<h2>Common length limits to know</h2>
<ul>
<li><strong>Meta descriptions:</strong> about 150–160 characters before search engines cut them off.</li>
<li><strong>Page titles:</strong> roughly 50–60 characters.</li>
<li><strong>X (Twitter) posts:</strong> 280 characters on standard accounts.</li>
<li><strong>College application essays:</strong> often capped at 500–650 words — check your exact prompt.</li>
<li><strong>Abstracts:</strong> typically 150–300 words depending on the journal.</li>
</ul>
<h2>How words and characters are counted</h2>
<p>A word is any run of characters separated by spaces or line breaks, so "well-known" counts as one word and "e-mail address" as two. Characters include spaces and punctuation, which is how most character-limited fields (meta descriptions, social posts, SMS) count them. Reading time is based on an average silent-reading speed of about 200 words per minute.</p>
<h2>Private by design</h2>
<p>Unpublished essays, cover letters and client copy never leave your browser — counting happens locally, so there is nothing to leak or log.</p>
""",
    },
    {
        "path": "/text-tools/case-converter/", "name": "Case Converter",
        "short": "UPPERCASE, lowercase, Title, camelCase, snake_case.",
        "cat": "text", "group": "text", "appcat": "UtilitiesApplication",
        "kw": "case converter uppercase lowercase title case camelcase snake case pascalcase capitalize",
        "title": "Case Converter — Upper, Lower, Title, camelCase | RealOnlineTools",
        "desc": "Convert text to UPPERCASE, lowercase, Title Case, camelCase, PascalCase or snake_case in one click. Free, instant and private — nothing is uploaded.",
        "related": ["/text-tools/word-counter/", "/text-tools/text-cleaner/", "/text-tools/text-diff/", "/text-tools/lorem-ipsum/"],
        "guide": """
<h2>How to change text case</h2>
<ol>
<li>Paste your text into the editor.</li>
<li>Click the case you want: UPPERCASE, lowercase, Title Case, snake_case, camelCase or PascalCase.</li>
<li>Copy the converted result.</li>
</ol>
<h2>Which case should you use?</h2>
<ul>
<li><strong>UPPERCASE</strong> — short labels, warnings and acronyms. Avoid it for long passages: it is harder to read and reads as shouting.</li>
<li><strong>lowercase</strong> — normalising email addresses, tags and data before comparing them.</li>
<li><strong>Title Case</strong> — headlines, book and article titles, and headings.</li>
<li><strong>camelCase</strong> — variable and function names in JavaScript, Java and many APIs (<code>totalPrice</code>).</li>
<li><strong>PascalCase</strong> — class and component names (<code>UserProfile</code>).</li>
<li><strong>snake_case</strong> — Python variables, database columns and file names (<code>total_price</code>).</li>
</ul>
<h2>Fixing caps-lock accidents</h2>
<p>Typed a whole paragraph with Caps Lock on? Convert it to lowercase, then fix the first letter of each sentence — much faster than retyping. If the pasted text also has messy spacing or line breaks, run it through the <a href="/text-tools/text-cleaner/">Text Cleaner</a> first.</p>
""",
    },
    {
        "path": "/text-tools/text-cleaner/", "name": "Text Cleaner",
        "short": "Remove extra spaces, blank lines & line breaks.",
        "cat": "text", "group": "text", "appcat": "UtilitiesApplication",
        "kw": "remove extra spaces line breaks clean text whitespace blank lines format",
        "title": "Text Cleaner — Remove Extra Spaces & Line Breaks | RealOnlineTools",
        "desc": "Remove extra spaces, tabs and unwanted line breaks from text copied from PDFs, emails or websites. Clean text instantly in your browser, free.",
        "related": ["/text-tools/case-converter/", "/text-tools/word-counter/", "/pdf-tools/pdf-to-text/", "/text-tools/text-diff/"],
        "guide": """
<h2>How to clean up messy text</h2>
<ol>
<li>Paste text copied from a PDF, email, website or spreadsheet.</li>
<li>Click <strong>Clean Text</strong>. Every run of spaces, tabs and line breaks is collapsed into a single space and the ends are trimmed, giving one clean, continuous block of text.</li>
<li>Copy the tidy result with <strong>Copy Result</strong>.</li>
</ol>
<h2>Why copied text gets messy</h2>
<p>PDFs store text line-by-line, so copying a paragraph often produces a hard line break at the end of every visual line. Emails add quoting and trailing spaces, web pages carry tabs and non-breaking spaces, and spreadsheets bring stray padding. Pasted into a form or document, that hidden formatting breaks layouts, inflates character counts and makes search-and-replace unreliable.</p>
<h2>Typical uses</h2>
<ul>
<li>Preparing text extracted with <a href="/pdf-tools/pdf-to-text/">PDF to Text</a> for editing.</li>
<li>Cleaning product descriptions or lists before importing them into a store or CMS.</li>
<li>Getting an accurate <a href="/text-tools/word-counter/">word and character count</a> for a submission.</li>
<li>Normalising data before comparing two versions with the <a href="/text-tools/text-diff/">Diff Checker</a>.</li>
</ul>
""",
    },
    {
        "path": "/text-tools/text-diff/", "name": "Text Diff Checker",
        "short": "Compare two texts and highlight differences.",
        "cat": "text", "group": "text", "appcat": "DeveloperApplication",
        "kw": "diff checker compare text difference two texts changes highlight",
        "title": "Diff Checker — Compare Two Texts Online Free | RealOnlineTools",
        "desc": "Compare two blocks of text and highlight every addition and deletion. Free online diff checker for documents, code and contracts. Runs privately.",
        "h1": "Text Diff Checker",
        "related": ["/text-tools/text-cleaner/", "/text-tools/word-counter/", "/text-tools/case-converter/", "/pdf-tools/pdf-to-text/"],
        "guide": """
<h2>How to compare two texts</h2>
<ol>
<li>Paste the original version into the first box.</li>
<li>Paste the changed version into the second box.</li>
<li>Click <strong>Compare Text</strong> — additions and deletions are highlighted so you can review every change.</li>
</ol>
<h2>What people use a diff checker for</h2>
<ul>
<li><strong>Contracts and agreements:</strong> confirm exactly what the other side changed in a "minor revision" before you sign.</li>
<li><strong>Essays and articles:</strong> see what an editor rewrote.</li>
<li><strong>Code and config files:</strong> spot the one changed line between two snippets without installing Git.</li>
<li><strong>Data checks:</strong> find the row that differs between two exported lists.</li>
</ul>
<h2>Getting a cleaner comparison</h2>
<p>Differences in spacing and line breaks show up as changes too. If two texts came from different sources (for example, a PDF and a Word document), run both through the <a href="/text-tools/text-cleaner/">Text Cleaner</a> first so the diff only shows real wording changes. Because comparison happens in your browser, confidential drafts are never uploaded.</p>
""",
    },
    {
        "path": "/text-tools/lorem-ipsum/", "name": "Lorem Ipsum Generator",
        "short": "Generate placeholder paragraphs for mockups.",
        "cat": "text", "group": "text", "appcat": "DesignApplication",
        "kw": "lorem ipsum placeholder dummy text filler generator",
        "related": ["/text-tools/word-counter/", "/text-tools/case-converter/", "/pdf-tools/text-to-pdf/", "/image-tools/favicon-generator/"],
        "guide": """
<h2>How to generate lorem ipsum</h2>
<ol>
<li>Enter how many paragraphs of placeholder text you need.</li>
<li>Click <strong>Generate</strong>.</li>
<li>Use <strong>Copy to Clipboard</strong> and paste it into your design, template or prototype.</li>
</ol>
<h2>Where lorem ipsum comes from</h2>
<p>Lorem ipsum is scrambled Latin derived from <em>De finibus bonorum et malorum</em>, a philosophical work by Cicero written in 45 BC. Typesetters have used it as filler since at least the 1500s, and it became standard in desktop publishing because its mix of short and long words looks like natural text without distracting readers with meaning.</p>
<h2>When to use placeholder text — and when not to</h2>
<ul>
<li><strong>Good for:</strong> testing typography, line length, spacing and how a layout handles long or short paragraphs.</li>
<li><strong>Be careful with:</strong> headings, buttons and navigation. Real labels have very different lengths, so prototype those with realistic copy.</li>
<li><strong>Never ship it:</strong> search engines treat lorem ipsum as low-quality content. Search your project for "lorem" before launch.</li>
</ul>
""",
    },
    {
        "path": "/text-tools/speech-tools/", "name": "Text to Speech & Dictation",
        "short": "Read text aloud or dictate with your voice.",
        "cat": "text", "group": "text", "appcat": "UtilitiesApplication",
        "kw": "text to speech speech to text read aloud dictation voice typing tts",
        "title": "Text to Speech & Speech to Text Online Free | RealOnlineTools",
        "desc": "Read any text aloud with natural voices or type with your voice using dictation. Free text-to-speech and speech-to-text that runs in your browser.",
        "h1": "Text to Speech & Speech to Text",
        "related": ["/text-tools/word-counter/", "/text-tools/text-cleaner/", "/text-tools/case-converter/", "/pdf-tools/pdf-to-text/"],
        "guide": """
<h2>How to use text to speech</h2>
<ol>
<li>Paste or type text into the editor.</li>
<li>Click <strong>Read Aloud</strong>. The text is spoken with a voice installed on your device or browser.</li>
</ol>
<h2>How to use speech to text (dictation)</h2>
<ol>
<li>Click <strong>Start Dictation</strong> and allow microphone access when your browser asks.</li>
<li>Speak naturally — your words appear in the editor as you talk.</li>
<li>Edit, then copy the transcript.</li>
</ol>
<h2>Browser support and privacy</h2>
<p>Both features use the Web Speech API built into modern browsers. Text-to-speech works in all major browsers; the available voices and languages depend on your operating system. Dictation works best in Chrome and Edge. Note that some browsers send microphone audio to their own speech service to transcribe it — RealOnlineTools never receives or stores your audio or text.</p>
<h2>Handy uses</h2>
<ul>
<li><strong>Proofreading:</strong> hearing your writing read aloud exposes missing words and clumsy sentences that your eyes skip.</li>
<li><strong>Accessibility:</strong> listen to long articles or documents instead of reading on screen.</li>
<li><strong>Fast drafting:</strong> most people speak three times faster than they type.</li>
</ul>
""",
    },
    # ------------------------------------------------------------ CALCULATORS
    {
        "path": "/calculators/emi-calculator/", "name": "EMI Calculator",
        "short": "Monthly EMI, total interest & payment for any loan.",
        "cat": "calc", "group": "finance", "appcat": "FinanceApplication",
        "kw": "emi loan home loan car loan personal loan monthly installment interest",
        "title": "EMI Calculator — Home, Car & Personal Loan | RealOnlineTools",
        "desc": "Calculate your loan EMI, total interest and total payment instantly. Free EMI calculator for home, car and personal loans using the reducing-balance method.",
        "related": ["/calculators/sip-calculator/", "/calculators/compound-interest-calculator/", "/calculators/savings-goal-calculator/", "/calculators/gst-calculator/"],
        "guide": """
<h2>How to use the EMI calculator</h2>
<ol>
<li>Enter the <strong>loan amount</strong> (principal) you plan to borrow.</li>
<li>Enter the <strong>annual interest rate</strong> quoted by the lender.</li>
<li>Enter the <strong>tenure in years</strong>. Your monthly EMI, total interest and total payment update instantly.</li>
</ol>
<h2>EMI formula</h2>
<p><strong>EMI = P × r × (1 + r)<sup>n</sup> ÷ [(1 + r)<sup>n</sup> − 1]</strong></p>
<p>where <em>P</em> is the principal, <em>r</em> is the monthly interest rate (annual rate ÷ 12 ÷ 100) and <em>n</em> is the number of monthly instalments (years × 12). This is the reducing-balance method used by banks and NBFCs for home, car and personal loans.</p>
<h2>Worked example</h2>
<p>A ₹5,00,000 loan at 8.5% for 5 years: r = 8.5 ÷ 12 ÷ 100 = 0.007083 and n = 60. The EMI comes to about <strong>₹10,258</strong>. Over 60 months you repay about ₹6,15,500 — roughly ₹1,15,500 of which is interest.</p>
<h2>How to lower your total interest</h2>
<ul>
<li><strong>Shorter tenure:</strong> a higher EMI, but far less total interest. Try 5 vs 7 years above and compare.</li>
<li><strong>Bigger down payment:</strong> every rupee you don't borrow saves interest for the whole term.</li>
<li><strong>Part-prepayments:</strong> early in the loan most of each EMI is interest, so prepaying in the first years has the biggest effect.</li>
<li><strong>Compare the rate, not just the EMI:</strong> a 0.5% lower rate on a 20-year home loan can save lakhs.</li>
</ul>
<p>Results are estimates; your lender's schedule may differ slightly because of processing fees, rounding and the exact disbursal date.</p>
""",
    },
    {
        "path": "/calculators/sip-calculator/", "name": "SIP Calculator",
        "short": "Estimate mutual fund SIP returns & maturity value.",
        "cat": "calc", "group": "finance", "appcat": "FinanceApplication",
        "kw": "sip mutual fund systematic investment plan returns maturity wealth",
        "title": "SIP Calculator — Mutual Fund Returns Estimator | RealOnlineTools",
        "desc": "Estimate the future value of a monthly SIP. See total invested, estimated returns and maturity amount for any mutual fund SIP. Free and private.",
        "related": ["/calculators/compound-interest-calculator/", "/calculators/emi-calculator/", "/calculators/savings-goal-calculator/", "/calculators/percentage-calculator/"],
        "guide": """
<h2>How to use the SIP calculator</h2>
<ol>
<li>Enter your <strong>monthly SIP amount</strong>.</li>
<li>Enter the <strong>expected annual return</strong> (a long-term assumption, not a guarantee).</li>
<li>Enter the <strong>investment period in years</strong> to see invested amount, estimated gains and maturity value.</li>
</ol>
<h2>SIP formula</h2>
<p><strong>FV = P × [(1 + r)<sup>n</sup> − 1] ÷ r × (1 + r)</strong></p>
<p>where <em>P</em> is the monthly instalment, <em>r</em> is the monthly rate (annual return ÷ 12 ÷ 100) and <em>n</em> is the number of months. The final (1 + r) term assumes each instalment is invested at the start of the month.</p>
<h2>Worked example</h2>
<p>₹5,000 a month for 10 years at an assumed 12% a year: you invest ₹6,00,000 in total, and the estimated maturity value is about <strong>₹11.6 lakh</strong> — over ₹5.6 lakh of it from compounding.</p>
<h2>Things to keep in mind</h2>
<ul>
<li><strong>Returns aren't fixed.</strong> Equity funds go up and down; the calculator shows what a constant average return would produce. Try a conservative and an optimistic rate to see a range.</li>
<li><strong>Time matters more than amount.</strong> Doubling the period usually does more than doubling the SIP — compare 10 vs 20 years.</li>
<li><strong>Taxes, exit loads and expense ratios</strong> are not included and reduce real returns.</li>
</ul>
<p>Mutual fund investments are subject to market risks; this calculator is for planning only and is not financial advice.</p>
""",
    },
    {
        "path": "/calculators/compound-interest-calculator/", "name": "Compound Interest Calculator",
        "short": "Simple & compound interest with any compounding.",
        "cat": "calc", "group": "finance", "appcat": "FinanceApplication",
        "kw": "compound interest simple interest calculator growth fd investment",
        "title": "Compound Interest Calculator (Simple & Compound) | RealOnlineTools",
        "desc": "Calculate simple interest or compound interest with annual or monthly compounding. See final amount and interest earned instantly. Free calculator.",
        "h1": "Compound & Simple Interest Calculator",
        "related": ["/calculators/sip-calculator/", "/calculators/savings-goal-calculator/", "/calculators/emi-calculator/", "/calculators/percentage-calculator/"],
        "guide": """
<h2>How to calculate interest</h2>
<ol>
<li>Enter the <strong>principal</strong>, the <strong>annual interest rate</strong> and the <strong>time in years</strong>.</li>
<li>Choose simple interest, or compound interest compounded annually or monthly.</li>
<li>Click calculate to see the final amount and the interest earned.</li>
</ol>
<h2>Formulas</h2>
<p><strong>Simple interest:</strong> A = P × (1 + r × t)</p>
<p><strong>Compound interest:</strong> A = P × (1 + r ÷ n)<sup>n × t</sup></p>
<p><em>P</em> = principal, <em>r</em> = annual rate as a decimal, <em>t</em> = years, <em>n</em> = compounding periods per year (1 for annual, 12 for monthly compounding). Interest earned is A − P.</p>
<h2>Worked example</h2>
<p>₹1,00,000 at 8% for 10 years:</p>
<ul>
<li>Simple interest: 1,00,000 × (1 + 0.08 × 10) = <strong>₹1,80,000</strong></li>
<li>Compounded yearly: 1,00,000 × 1.08<sup>10</sup> ≈ <strong>₹2,15,892</strong></li>
<li>Compounded monthly: ≈ <strong>₹2,21,964</strong></li>
</ul>
<p>The extra ₹35,000–42,000 is "interest on interest" — the reason compounding rewards starting early.</p>
<h2>The Rule of 72</h2>
<p>A quick mental shortcut: divide 72 by the annual rate to estimate how many years it takes money to double. At 8%, 72 ÷ 8 ≈ 9 years; at 12%, about 6 years.</p>
""",
    },
    {
        "path": "/calculators/savings-goal-calculator/", "name": "Savings Goal Calculator",
        "short": "How much to save each month to hit a target.",
        "cat": "calc", "group": "finance", "appcat": "FinanceApplication",
        "kw": "savings goal monthly saving target plan emergency fund",
        "related": ["/calculators/sip-calculator/", "/calculators/compound-interest-calculator/", "/calculators/emi-calculator/", "/calculators/countdown-calculator/"],
        "guide": """
<h2>How to plan a savings goal</h2>
<ol>
<li>Enter your <strong>target amount</strong> — a house deposit, a car, an emergency fund or a trip.</li>
<li>Enter what you have <strong>already saved</strong>.</li>
<li>Enter the <strong>number of years</strong> and an expected <strong>annual return</strong> (use 0 for a plain savings account).</li>
<li>The calculator shows the monthly amount you need to put aside.</li>
</ol>
<h2>How it's calculated</h2>
<p>With a 0% return the maths is simple: (goal − current savings) ÷ months. With a positive return, your existing savings grow first: FV = current × (1 + r)<sup>months</sup>, with r = annual rate ÷ 12. The remaining gap is then covered by monthly deposits using the future-value-of-annuity formula: <strong>monthly = gap × r ÷ [(1 + r)<sup>months</sup> − 1]</strong>.</p>
<h2>Worked example</h2>
<p>Goal 10,00,000, already saved 1,00,000, 5 years, 7% return. Your existing savings grow to about 1,41,800, leaving a gap of 8,58,200, which needs roughly <strong>12,000 a month</strong>. Without any return you would need 15,000 a month.</p>
<h2>Make the goal stick</h2>
<ul>
<li>Automate the transfer on payday so saving happens before spending.</li>
<li>Build a 3–6 month emergency fund before investing for other goals.</li>
<li>Re-run the numbers every year and adjust as your income changes.</li>
</ul>
""",
    },
    {
        "path": "/calculators/gst-calculator/", "name": "GST Calculator",
        "short": "Add or remove GST / sales tax from any price.",
        "cat": "calc", "group": "finance", "appcat": "FinanceApplication",
        "kw": "gst calculator sales tax vat add remove tax inclusive exclusive 5 12 18 28",
        "title": "GST Calculator — Add or Remove GST (5%, 18%) | RealOnlineTools",
        "desc": "Add GST to a price or remove GST from an inclusive amount at 5%, 12%, 18%, 28% or any custom rate. Also works for VAT and sales tax. Free calculator.",
        "h1": "GST Calculator (Add or Remove GST)",
        "related": ["/calculators/discount-calculator/", "/calculators/profit-loss-calculator/", "/calculators/percentage-calculator/", "/calculators/emi-calculator/"],
        "guide": """
<h2>How to calculate GST</h2>
<ol>
<li>Enter the amount.</li>
<li>Choose <strong>Add GST</strong> (the amount is before tax) or <strong>Remove GST</strong> (the amount already includes tax).</li>
<li>Pick a rate such as 5%, 12%, 18% or 28%, or enter a custom rate. The tax amount and final price appear instantly.</li>
</ol>
<h2>GST formulas</h2>
<p><strong>Adding GST:</strong> GST = amount × rate ÷ 100; total = amount + GST.</p>
<p><strong>Removing GST:</strong> base price = inclusive amount ÷ (1 + rate ÷ 100); GST = inclusive amount − base price.</p>
<h2>Worked examples</h2>
<ul>
<li><strong>Add 18% to ₹1,000:</strong> GST = ₹180, total = <strong>₹1,180</strong>.</li>
<li><strong>Remove 18% from ₹1,180:</strong> base = 1,180 ÷ 1.18 = <strong>₹1,000</strong>, GST = ₹180.</li>
</ul>
<p>A common mistake is to remove GST by subtracting 18% of the inclusive price (1,180 × 18% = ₹212.40) — that over-counts the tax. Always divide by 1 + rate.</p>
<h2>CGST, SGST and IGST</h2>
<p>For a sale within one Indian state, the GST is split equally into CGST and SGST — 18% becomes 9% + 9%. For an inter-state sale, the full rate is charged as IGST. The total tax is the same either way. The same calculator works for VAT or US sales tax — just enter your local rate.</p>
""",
    },
    {
        "path": "/calculators/discount-calculator/", "name": "Discount Calculator",
        "short": "Sale price after % off, plus tax.",
        "cat": "calc", "group": "finance", "appcat": "FinanceApplication",
        "kw": "discount percent off sale price savings tax shopping",
        "related": ["/calculators/percentage-calculator/", "/calculators/gst-calculator/", "/calculators/profit-loss-calculator/", "/calculators/savings-goal-calculator/"],
        "guide": """
<h2>How to calculate a discount</h2>
<ol>
<li>Enter the <strong>original price</strong>.</li>
<li>Enter the <strong>discount percentage</strong>.</li>
<li>Optionally add a <strong>tax rate</strong> to see the final price at checkout.</li>
</ol>
<h2>Discount formula</h2>
<p><strong>Discount = price × discount% ÷ 100</strong>; sale price = price − discount. Tax is then applied to the discounted price: final = sale price × (1 + tax% ÷ 100).</p>
<h2>Worked example</h2>
<p>A ₹2,499 jacket at 30% off: discount = ₹749.70, sale price = <strong>₹1,749.30</strong>. With 12% tax on top, you pay about ₹1,959.</p>
<h2>Stacked discounts are not added together</h2>
<p>"40% off + an extra 20% off" is not 60% off. The second discount applies to the already-reduced price: 100 → 60 → 48, a total discount of <strong>52%</strong>. To check a stacked deal, run the first discount, then use the sale price as the new original price.</p>
<h2>Smart shopping tips</h2>
<ul>
<li>Compare the final price including tax and shipping, not the headline percentage.</li>
<li>Check whether the "original" price was ever actually charged — inflated list prices make discounts look bigger.</li>
</ul>
""",
    },
    {
        "path": "/calculators/profit-loss-calculator/", "name": "Profit & Loss Calculator",
        "short": "Profit, loss, markup % and margin %.",
        "cat": "calc", "group": "finance", "appcat": "FinanceApplication",
        "kw": "profit loss margin markup cost price selling price percentage business",
        "related": ["/calculators/discount-calculator/", "/calculators/gst-calculator/", "/calculators/percentage-calculator/", "/calculators/savings-goal-calculator/"],
        "guide": """
<h2>How to calculate profit and loss</h2>
<ol>
<li>Enter the <strong>cost price</strong> (what you paid).</li>
<li>Enter the <strong>selling price</strong> (what you sold it for).</li>
<li>Switch between the amount view and the margin view to see profit/loss, markup % and margin %.</li>
</ol>
<h2>Formulas</h2>
<ul>
<li><strong>Profit (or loss)</strong> = selling price − cost price</li>
<li><strong>Markup % (profit %)</strong> = profit ÷ cost price × 100</li>
<li><strong>Margin %</strong> = profit ÷ selling price × 100</li>
</ul>
<h2>Markup vs margin — the classic mix-up</h2>
<p>Buy for 100 and sell for 150: profit is 50. Markup is 50 ÷ 100 = <strong>50%</strong>, but margin is 50 ÷ 150 = <strong>33.3%</strong>. School textbooks usually ask for profit % on cost (markup), while businesses usually talk about margin on sales. Mixing them up when setting prices can wipe out your profit — a "40% margin" requires a 66.7% markup.</p>
<h2>Worked loss example</h2>
<p>Cost 800, sold for 680: loss = 120, loss % = 120 ÷ 800 × 100 = <strong>15%</strong>.</p>
""",
    },
    {
        "path": "/calculators/percentage-calculator/", "name": "Percentage Calculator",
        "short": "X% of Y and 'what percent is X of Y'.",
        "cat": "calc", "group": "math", "appcat": "UtilitiesApplication",
        "kw": "percentage percent of what percent increase decrease marks",
        "title": "Percentage Calculator — X% of Y & % Of | RealOnlineTools",
        "desc": "Free percentage calculator: find X% of a number or what percent one number is of another. Instant results with formulas and examples. Private.",
        "related": ["/calculators/percentage-to-grade-converter/", "/calculators/discount-calculator/", "/calculators/gst-calculator/", "/calculators/fraction-calculator/"],
        "guide": """
<h2>How to use the percentage calculator</h2>
<ol>
<li>Choose a mode: <strong>"What is X% of Y?"</strong> or <strong>"X is what percent of Y?"</strong></li>
<li>Enter the two numbers. The answer updates instantly.</li>
</ol>
<h2>Percentage formulas</h2>
<ul>
<li><strong>X% of Y</strong> = X ÷ 100 × Y. Example: 15% of 2,400 = 0.15 × 2,400 = <strong>360</strong>.</li>
<li><strong>X as a percent of Y</strong> = X ÷ Y × 100. Example: 42 out of 60 = 42 ÷ 60 × 100 = <strong>70%</strong>.</li>
<li><strong>Percentage change</strong> = (new − old) ÷ old × 100. Example: price rises from 80 to 100 → +25%.</li>
</ul>
<h2>Everyday uses</h2>
<ul>
<li><strong>Exam marks:</strong> 438 out of 500 = 87.6%. Convert it to a letter grade with the <a href="/calculators/percentage-to-grade-converter/">Percentage to Grade Converter</a>.</li>
<li><strong>Tips and taxes:</strong> 18% of a bill, or use the <a href="/calculators/gst-calculator/">GST Calculator</a> for tax-inclusive prices.</li>
<li><strong>Shopping:</strong> work out savings with the <a href="/calculators/discount-calculator/">Discount Calculator</a>.</li>
</ul>
<h2>Mental-math shortcut</h2>
<p>X% of Y equals Y% of X. So 8% of 50 is the same as 50% of 8 — which is obviously 4.</p>
""",
    },
    {
        "path": "/calculators/fraction-calculator/", "name": "Fraction Calculator",
        "short": "Add, subtract, multiply & divide fractions.",
        "cat": "calc", "group": "math", "appcat": "EducationalApplication",
        "kw": "fraction add subtract multiply divide simplify numerator denominator",
        "related": ["/calculators/percentage-calculator/", "/calculators/scientific-calculator/", "/calculators/unit-converter/", "/calculators/random-number-generator/"],
        "guide": """
<h2>How to use the fraction calculator</h2>
<ol>
<li>Enter the numerator and denominator of the first fraction.</li>
<li>Choose an operation: +, −, × or ÷.</li>
<li>Enter the second fraction. The result is shown in its simplest form.</li>
</ol>
<h2>Fraction rules</h2>
<ul>
<li><strong>Add:</strong> a/b + c/d = (a×d + c×b) ÷ (b×d)</li>
<li><strong>Subtract:</strong> a/b − c/d = (a×d − c×b) ÷ (b×d)</li>
<li><strong>Multiply:</strong> a/b × c/d = (a×c) ÷ (b×d)</li>
<li><strong>Divide:</strong> a/b ÷ c/d = (a×d) ÷ (b×c) — "keep, change, flip"</li>
</ul>
<p>The result is then simplified by dividing the top and bottom by their greatest common divisor (GCD).</p>
<h2>Worked example</h2>
<p>2/3 + 3/4 = (2×4 + 3×3) ÷ (3×4) = 17/12, which is already in lowest terms. As a mixed number that is <strong>1 5/12</strong>.</p>
<p>Another: 5/6 ÷ 10/9 = (5×9) ÷ (6×10) = 45/60, and dividing both by the GCD 15 gives <strong>3/4</strong>.</p>
""",
    },
    {
        "path": "/calculators/scientific-calculator/", "name": "Scientific Calculator",
        "short": "Trig, logs, powers & roots in DEG or RAD.",
        "cat": "calc", "group": "math", "appcat": "EducationalApplication",
        "kw": "scientific calculator sin cos tan log ln power root degree radian",
        "related": ["/calculators/fraction-calculator/", "/calculators/percentage-calculator/", "/calculators/unit-converter/", "/calculators/random-number-generator/"],
        "guide": """
<h2>How to use the scientific calculator</h2>
<ol>
<li>Tap the keys or type with your keyboard to build an expression.</li>
<li>Choose <strong>DEG</strong> or <strong>RAD</strong> before using sin, cos or tan.</li>
<li>Press <strong>=</strong> to evaluate. Brackets are respected, so you can enter whole formulas at once.</li>
</ol>
<h2>Degrees or radians?</h2>
<p>This is the number-one source of "wrong" answers. sin(30) is 0.5 in degree mode but −0.988 in radian mode. School geometry and most everyday angles use degrees; calculus, physics formulas and programming languages use radians. 180° = π radians.</p>
<h2>Order of operations</h2>
<p>Expressions follow standard precedence (BODMAS / PEMDAS): brackets, then powers and roots, then multiplication and division, then addition and subtraction. So 2 + 3 × 4 = 14, while (2 + 3) × 4 = 20. When in doubt, add brackets.</p>
<h2>log vs ln</h2>
<p><strong>log</strong> is base 10 (log 1000 = 3). <strong>ln</strong> is the natural logarithm, base e ≈ 2.71828 (ln e = 1). Use ln for continuous growth and decay problems.</p>
""",
    },
    {
        "path": "/calculators/unit-converter/", "name": "Unit Converter",
        "short": "Length, weight, area, temperature & more.",
        "cat": "calc", "group": "math", "appcat": "UtilitiesApplication",
        "kw": "unit converter cm to inches kg to lbs feet meters celsius fahrenheit length weight area",
        "title": "Unit Converter — Length, Weight, Temperature | RealOnlineTools",
        "related": ["/calculators/scientific-calculator/", "/calculators/timezone-converter/", "/calculators/currency-converter/", "/calculators/bmi-calculator/"],
        "guide": """
<h2>How to convert units</h2>
<ol>
<li>Choose a category such as length, weight, area or temperature.</li>
<li>Select the unit you're converting from and the unit you want.</li>
<li>Type a value — the converted result appears instantly.</li>
</ol>
<h2>How conversion works</h2>
<p>Each unit is stored as a multiple of one base unit (metres for length, kilograms for weight). Your value is converted to the base unit, then into the target unit, which keeps every pair accurate. Temperature is the exception because its scales don't start at the same zero: °F = °C × 9/5 + 32 and °C = (°F − 32) × 5/9.</p>
<h2>Handy conversions to remember</h2>
<ul>
<li>1 inch = 2.54 cm (exact) · 1 foot = 30.48 cm</li>
<li>1 mile ≈ 1.609 km · 1 km ≈ 0.621 miles</li>
<li>1 kg ≈ 2.2046 lb · 1 lb ≈ 453.6 g</li>
<li>1 acre ≈ 4,047 m² · 1 hectare = 10,000 m² ≈ 2.47 acres</li>
<li>0 °C = 32 °F · 37 °C (body temperature) ≈ 98.6 °F · 100 °C = 212 °F</li>
</ul>
<h2>Height in feet and inches</h2>
<p>Need 5′ 8″ in centimetres? (5 × 12 + 8) × 2.54 = <strong>172.7 cm</strong>.</p>
""",
    },
    {
        "path": "/calculators/random-number-generator/", "name": "Random Number Generator",
        "short": "Secure random numbers in any range.",
        "cat": "calc", "group": "math", "appcat": "UtilitiesApplication",
        "kw": "random number generator pick number range lottery dice raffle",
        "related": ["/calculators/scientific-calculator/", "/calculators/fraction-calculator/", "/text-tools/lorem-ipsum/", "/calculators/percentage-calculator/"],
        "guide": """
<h2>How to generate random numbers</h2>
<ol>
<li>Enter the <strong>minimum</strong> and <strong>maximum</strong> values (both included).</li>
<li>Optionally enable multiple numbers and choose how many you need.</li>
<li>Click generate. Every click produces a fresh, independent result.</li>
</ol>
<h2>How random is it?</h2>
<p>The generator uses the browser's cryptographically secure random source, <code>crypto.getRandomValues()</code>, rather than the basic <code>Math.random()</code>. That makes results unpredictable and suitable for fair draws — the same source browsers use to create encryption keys.</p>
<h2>Popular uses</h2>
<ul>
<li><strong>Giveaways and raffles:</strong> number your entries, then pick a winner between 1 and the total.</li>
<li><strong>Classrooms:</strong> choose a student or a question at random.</li>
<li><strong>Games:</strong> roll a die (1–6), flip a coin (1–2) or pick a card.</li>
<li><strong>Sampling:</strong> select random rows for a survey or audit.</li>
</ul>
<p>Tip: for a public giveaway, record your screen while you generate the number so participants can see the draw was fair.</p>
""",
    },
    {
        "path": "/calculators/bmi-calculator/", "name": "BMI Calculator",
        "short": "Body Mass Index in metric or imperial units.",
        "cat": "calc", "group": "health", "appcat": "HealthApplication",
        "kw": "bmi body mass index healthy weight obese overweight kg cm feet",
        "title": "BMI Calculator — Body Mass Index (kg, lbs) | RealOnlineTools",
        "desc": "Calculate your Body Mass Index in kg/cm or lbs/feet and see whether you're underweight, healthy, overweight or obese. Free, private BMI calculator.",
        "related": ["/calculators/ideal-weight-calculator/", "/calculators/body-fat-calculator/", "/calculators/calorie-calculator/", "/calculators/bmr-calculator/"],
        "guide": """
<h2>How to calculate your BMI</h2>
<ol>
<li>Choose metric (cm, kg) or imperial (ft/in, lb).</li>
<li>Enter your height and weight. Your BMI and category appear instantly on the scale.</li>
</ol>
<h2>BMI formula</h2>
<p><strong>Metric:</strong> BMI = weight (kg) ÷ height (m)²</p>
<p><strong>Imperial:</strong> BMI = 703 × weight (lb) ÷ height (in)²</p>
<p>Example: 70 kg and 175 cm → 70 ÷ 1.75² = <strong>22.9</strong> (healthy range).</p>
<h2>BMI categories for adults (WHO)</h2>
<ul>
<li>Below 18.5 — underweight</li>
<li>18.5 – 24.9 — healthy weight</li>
<li>25.0 – 29.9 — overweight</li>
<li>30.0 and above — obese</li>
</ul>
<p>Some health bodies recommend lower cut-offs for people of South Asian and East Asian descent (for example, overweight from 23), because health risks rise at a lower BMI.</p>
<h2>Limitations of BMI</h2>
<p>BMI can't tell muscle from fat, so very muscular people may read as "overweight". It also doesn't show where fat is stored. For a fuller picture, pair it with the <a href="/calculators/body-fat-calculator/">Body Fat Calculator</a> and your waist measurement. BMI does not apply to children, teens or pregnant women in the same way. This tool is informational and not a medical diagnosis.</p>
""",
    },
    {
        "path": "/calculators/bmr-calculator/", "name": "BMR Calculator",
        "short": "Calories your body burns at rest.",
        "cat": "calc", "group": "health", "appcat": "HealthApplication",
        "kw": "bmr basal metabolic rate calories at rest mifflin st jeor",
        "related": ["/calculators/calorie-calculator/", "/calculators/bmi-calculator/", "/calculators/body-fat-calculator/", "/calculators/water-intake-calculator/"],
        "guide": """
<h2>How to calculate your BMR</h2>
<ol>
<li>Select your sex and unit system.</li>
<li>Enter your age, height and weight. Your Basal Metabolic Rate appears in calories per day.</li>
</ol>
<h2>Formula used: Mifflin–St Jeor</h2>
<p><strong>Men:</strong> BMR = 10 × weight (kg) + 6.25 × height (cm) − 5 × age + 5</p>
<p><strong>Women:</strong> BMR = 10 × weight (kg) + 6.25 × height (cm) − 5 × age − 161</p>
<p>Mifflin–St Jeor is generally considered more accurate for most adults than the older Harris–Benedict equation.</p>
<h2>Worked example</h2>
<p>A 30-year-old man, 75 kg, 178 cm: 750 + 1,112.5 − 150 + 5 = <strong>about 1,718 kcal/day</strong>. That's what his body would burn lying still all day.</p>
<h2>BMR vs TDEE</h2>
<p>BMR covers only basic functions — breathing, circulation, keeping warm. Your actual daily burn (TDEE) is higher because of movement and exercise. To plan weight loss or gain, use the <a href="/calculators/calorie-calculator/">Calorie &amp; TDEE Calculator</a>, which multiplies BMR by your activity level. Eating below your BMR for long periods is generally not recommended without medical supervision.</p>
""",
    },
    {
        "path": "/calculators/calorie-calculator/", "name": "Calorie & TDEE Calculator",
        "short": "Daily calories to maintain, lose or gain weight.",
        "cat": "calc", "group": "health", "appcat": "HealthApplication",
        "kw": "calorie calculator tdee maintenance calories weight loss gain deficit",
        "title": "Calorie Calculator — TDEE & Weight Loss Calories | RealOnlineTools",
        "desc": "Find your daily maintenance calories (TDEE) and targets for weight loss or gain. Uses the Mifflin-St Jeor formula with activity levels. Free and private.",
        "related": ["/calculators/bmr-calculator/", "/calculators/bmi-calculator/", "/calculators/water-intake-calculator/", "/calculators/ideal-weight-calculator/"],
        "guide": """
<h2>How to find your daily calories</h2>
<ol>
<li>Enter sex, age, height and weight.</li>
<li>Choose the activity level that matches a typical week.</li>
<li>Read your maintenance calories (TDEE) plus suggested targets for losing and gaining weight.</li>
</ol>
<h2>How TDEE is calculated</h2>
<p>First your BMR is estimated with the Mifflin–St Jeor equation. It is then multiplied by an activity factor — roughly 1.2 for sedentary, 1.375 for light exercise, 1.55 for moderate, 1.725 for very active and 1.9 for extremely active. The result is your Total Daily Energy Expenditure: the calories that keep your weight stable.</p>
<h2>Losing or gaining weight</h2>
<ul>
<li><strong>Weight loss:</strong> the calculator subtracts about 500 kcal/day, which works out to roughly 0.5 kg (1 lb) per week. It never suggests going below your BMR.</li>
<li><strong>Weight gain:</strong> a modest surplus of about 500 kcal/day; combine it with strength training so the gain is mostly muscle.</li>
</ul>
<h2>Worked example</h2>
<p>A 30-year-old woman, 65 kg, 165 cm, moderately active: BMR ≈ 1,370 kcal; TDEE ≈ 1,370 × 1.55 ≈ <strong>2,124 kcal</strong>. A weight-loss target would be about 1,624 kcal/day.</p>
<p>Treat these numbers as a starting point: track your weight for 2–3 weeks and adjust by 100–200 kcal if it isn't moving as expected. Not medical advice.</p>
""",
    },
    {
        "path": "/calculators/body-fat-calculator/", "name": "Body Fat Calculator",
        "short": "Body fat % with the US Navy tape method.",
        "cat": "calc", "group": "health", "appcat": "HealthApplication",
        "kw": "body fat percentage us navy method waist neck hip",
        "title": "Body Fat Calculator — US Navy Method | RealOnlineTools",
        "related": ["/calculators/bmi-calculator/", "/calculators/ideal-weight-calculator/", "/calculators/calorie-calculator/", "/calculators/bmr-calculator/"],
        "guide": """
<h2>How to measure for the body fat calculator</h2>
<ol>
<li><strong>Neck:</strong> measure just below the Adam's apple, with the tape sloping slightly down at the front.</li>
<li><strong>Waist:</strong> men measure horizontally at the navel; women at the narrowest point of the waist.</li>
<li><strong>Hips (women only):</strong> around the widest part of the buttocks.</li>
<li>Enter your height and measurements. Measure relaxed, not sucking in, and take each reading twice.</li>
</ol>
<h2>Formula: US Navy circumference method</h2>
<p><strong>Men:</strong> BF% = 495 ÷ (1.0324 − 0.19077 × log10(waist − neck) + 0.15456 × log10(height)) − 450</p>
<p><strong>Women:</strong> BF% = 495 ÷ (1.29579 − 0.35004 × log10(waist + hip − neck) + 0.22100 × log10(height)) − 450</p>
<p>All measurements are in centimetres. The method was developed for the US military because it needs only a tape measure and is typically within a few percentage points of lab methods.</p>
<h2>Typical body fat ranges (ACE)</h2>
<ul>
<li><strong>Men:</strong> athletes 6–13%, fitness 14–17%, average 18–24%, obese 25%+</li>
<li><strong>Women:</strong> athletes 14–20%, fitness 21–24%, average 25–31%, obese 32%+</li>
</ul>
<p>Track the trend over weeks using the same tape and time of day — that matters more than any single reading. Not medical advice.</p>
""",
    },
    {
        "path": "/calculators/ideal-weight-calculator/", "name": "Ideal Weight Calculator",
        "short": "Ideal body weight from your height.",
        "cat": "calc", "group": "health", "appcat": "HealthApplication",
        "kw": "ideal weight healthy weight for height devine formula",
        "related": ["/calculators/bmi-calculator/", "/calculators/body-fat-calculator/", "/calculators/calorie-calculator/", "/calculators/water-intake-calculator/"],
        "guide": """
<h2>How to find your ideal weight</h2>
<ol>
<li>Choose your sex.</li>
<li>Enter your height in centimetres or feet and inches. Your ideal body weight appears in kg and lb.</li>
</ol>
<h2>Formula used: Devine (1974)</h2>
<p><strong>Men:</strong> 50 kg + 2.3 kg for every inch over 5 feet</p>
<p><strong>Women:</strong> 45.5 kg + 2.3 kg for every inch over 5 feet</p>
<p>Example: a man who is 5′10″ (10 inches over 5 feet) → 50 + 2.3 × 10 = <strong>73 kg (about 161 lb)</strong>.</p>
<h2>Treat it as a guide, not a target</h2>
<p>The Devine formula was originally created to calculate medication doses, not to define the perfect body. It doesn't account for muscle mass, frame size or age. A healthy weight is really a range: for most adults, the weights that give a BMI between 18.5 and 24.9 at your height. Check yours with the <a href="/calculators/bmi-calculator/">BMI Calculator</a>, and look at the <a href="/calculators/body-fat-calculator/">Body Fat Calculator</a> for body composition.</p>
""",
    },
    {
        "path": "/calculators/water-intake-calculator/", "name": "Water Intake Calculator",
        "short": "How much water to drink per day.",
        "cat": "calc", "group": "health", "appcat": "HealthApplication",
        "kw": "water intake hydration how much water drink per day litres glasses",
        "title": "Water Intake Calculator — Daily Water Needs | RealOnlineTools",
        "related": ["/calculators/calorie-calculator/", "/calculators/bmr-calculator/", "/calculators/bmi-calculator/", "/calculators/ideal-weight-calculator/"],
        "guide": """
<h2>How to calculate daily water intake</h2>
<ol>
<li>Enter your body weight in kg or lb.</li>
<li>Choose your activity level.</li>
<li>See your daily target in litres and in 250 ml cups.</li>
</ol>
<h2>How it's calculated</h2>
<p>The baseline is about <strong>35 ml of water per kg of body weight</strong> per day, with extra added for exercise. A 70 kg person starts at 70 × 35 = 2,450 ml, or about 2.5 litres (10 cups), before activity is added.</p>
<h2>Do you need more?</h2>
<ul>
<li><strong>Hot or humid weather</strong> and high altitude increase fluid loss.</li>
<li><strong>Exercise:</strong> add roughly 400–800 ml per hour of activity, more if you sweat heavily.</li>
<li><strong>Pregnancy and breastfeeding</strong> raise fluid needs.</li>
<li><strong>Illness</strong> with fever, vomiting or diarrhoea.</li>
</ul>
<h2>Food counts too</h2>
<p>Around 20% of daily water typically comes from food such as fruit, vegetables, dal and soups. Tea, coffee and milk also count toward your intake. A simple check: pale-yellow urine usually means you're well hydrated. People with kidney or heart conditions should follow their doctor's fluid advice instead.</p>
""",
    },
    {
        "path": "/calculators/pregnancy-due-date-calculator/", "name": "Pregnancy Due Date Calculator",
        "short": "Estimated due date & current week of pregnancy.",
        "cat": "calc", "group": "health", "appcat": "HealthApplication",
        "kw": "pregnancy due date edd lmp weeks pregnant naegele",
        "title": "Pregnancy Due Date Calculator — by LMP, Weeks or Conception",
        "desc": "Find your due date from your last period, conception date or how many weeks pregnant you are. See your trimester and key milestones. Free and private.",
        "related": ["/calculators/date-difference-calculator/", "/calculators/countdown-calculator/", "/calculators/water-intake-calculator/", "/calculators/calorie-calculator/"],
        "guide": """
<h2>Three ways to calculate your due date</h2>
<ul>
<li><strong>Last period (LMP):</strong> enter the first day of your last menstrual period and your usual cycle length. This is the method doctors use at the first appointment.</li>
<li><strong>Conception date:</strong> if you know when you conceived (for example from ovulation tracking or IVF transfer timing), the due date is 266 days (38 weeks) after conception.</li>
<li><strong>Weeks pregnant:</strong> already know you're, say, 6 weeks 3 days pregnant from a scan? Enter it and the calculator counts forward to 40 weeks.</li>
</ul>
<h2>How the due date is estimated</h2>
<p>The calculator uses <strong>Naegele's rule</strong>: the due date is 280 days (40 weeks) after the first day of the LMP, assuming a 28-day cycle. If your cycle is longer or shorter, ovulation shifts too, so the due date moves by the same number of days — a 32-day cycle adds 4 days. Pregnancy weeks are counted from the LMP, which is about two weeks before conception.</p>
<h2>Quick answers: "If I'm X weeks pregnant, when is my due date?"</h2>
<p>Your due date is (40 − X) weeks from today. At 6 weeks pregnant it is 34 weeks away; at 7 weeks, 33 weeks; at 9 weeks, 31 weeks. Use the <em>Weeks pregnant</em> tab for the exact calendar date.</p>
<h2>Pregnancy trimesters and milestones</h2>
<ul>
<li><strong>First trimester:</strong> weeks 1–13 (ends at 13 weeks 6 days)</li>
<li><strong>Second trimester:</strong> weeks 14–27 — the detailed anatomy scan is usually done between 18 and 22 weeks</li>
<li><strong>Third trimester:</strong> week 28 until birth; 37 weeks onward counts as full term</li>
</ul>
<h2>Only an estimate</h2>
<p>Only about 4–5% of babies arrive on their exact due date; most are born within two weeks either side. An early ultrasound (before about 14 weeks) is the most accurate way to date a pregnancy, and your doctor or midwife may adjust your due date after it. Always follow your healthcare provider's guidance.</p>
""",
    },
    {
        "path": "/calculators/age-calculator/", "name": "Age Calculator",
        "short": "Exact age in years, months & days.",
        "cat": "calc", "group": "student", "appcat": "UtilitiesApplication",
        "kw": "age calculator date of birth how old exact age years months days next birthday",
        "title": "Age Calculator — Exact Age from Date of Birth | RealOnlineTools",
        "desc": "Calculate your exact age in years, months and days from your date of birth, plus the countdown to your next birthday. Free, private age calculator.",
        "related": ["/calculators/date-difference-calculator/", "/calculators/countdown-calculator/", "/calculators/pregnancy-due-date-calculator/", "/calculators/timezone-converter/"],
        "guide": """
<h2>How to calculate your age</h2>
<ol>
<li>Enter your <strong>date of birth</strong>.</li>
<li>Your exact age in years, months and days appears, along with how long until your next birthday.</li>
</ol>
<h2>How exact age is calculated</h2>
<p>Age is counted in calendar terms: completed years first, then completed months, then the remaining days. Because months have 28–31 days, the calculator borrows days from the previous month when needed — exactly the way you would do it by hand. Leap years are handled automatically.</p>
<p>Example: born 15 August 2000, on 10 March 2026 you are <strong>25 years, 6 months and 23 days</strong> old.</p>
<h2>When you need an exact age</h2>
<ul>
<li><strong>Exam and job applications:</strong> many forms set age limits "as on" a cut-off date. Use the <a href="/calculators/date-difference-calculator/">Date Difference Calculator</a> to measure your age on that specific date.</li>
<li><strong>Insurance, pensions and retirement</strong> planning.</li>
<li><strong>Children's milestones</strong> and school admissions.</li>
</ul>
<h2>Born on 29 February?</h2>
<p>In non-leap years, most legal systems treat 28 February or 1 March as your birthday — it varies by country. The calculator still counts your age precisely in days.</p>
""",
    },
    {
        "path": "/calculators/date-difference-calculator/", "name": "Date Difference Calculator",
        "short": "Days, weeks & months between two dates.",
        "cat": "calc", "group": "student", "appcat": "UtilitiesApplication",
        "kw": "days between dates date difference how many days weeks months duration",
        "title": "Days Between Dates — Date Difference Calculator | RealOnlineTools",
        "desc": "Count the exact days, weeks, months and years between two dates. Free date difference calculator for deadlines, notice periods and age on a date.",
        "related": ["/calculators/age-calculator/", "/calculators/countdown-calculator/", "/calculators/timezone-converter/", "/calculators/pregnancy-due-date-calculator/"],
        "guide": """
<h2>How to count days between two dates</h2>
<ol>
<li>Pick a <strong>start date</strong> and an <strong>end date</strong>.</li>
<li>See the gap as years, months and days, plus total weeks and total days.</li>
</ol>
<h2>Is the end date included?</h2>
<p>By convention, a date difference counts the days <em>between</em> the dates: from 1 March to 2 March is 1 day. If you need to count both the first and last day — for example, a hotel stay or a leave application covering both dates — add 1 to the total.</p>
<h2>Common uses</h2>
<ul>
<li><strong>Notice periods and contracts:</strong> how many days remain until a deadline.</li>
<li><strong>Age on a cut-off date:</strong> enter your birth date and an exam's "age as on" date.</li>
<li><strong>Interest and rent:</strong> calculate the exact number of days for pro-rated amounts.</li>
<li><strong>Project planning:</strong> total weeks between milestones.</li>
</ul>
<h2>Worked example</h2>
<p>From 1 January 2026 to 15 August 2026 is <strong>226 days</strong>, which is 32 weeks and 2 days, or 7 months and 14 days.</p>
<p>Counting to a future date instead? The <a href="/calculators/countdown-calculator/">Countdown Calculator</a> shows a live timer.</p>
""",
    },
    {
        "path": "/calculators/countdown-calculator/", "name": "Countdown Calculator",
        "short": "Live countdown of days until any date.",
        "cat": "calc", "group": "student", "appcat": "UtilitiesApplication",
        "kw": "countdown days until days left timer event exam birthday",
        "title": "Countdown Calculator — Days Until Any Date | RealOnlineTools",
        "related": ["/calculators/date-difference-calculator/", "/calculators/age-calculator/", "/calculators/timezone-converter/", "/calculators/savings-goal-calculator/"],
        "guide": """
<h2>How to count down to a date</h2>
<ol>
<li>Pick the date of your event — an exam, birthday, wedding, holiday or launch.</li>
<li>The number of days remaining appears instantly. In the final 24 hours it switches to a live hours, minutes and seconds countdown.</li>
<li>If the date has passed, it shows how many days ago it was.</li>
</ol>
<h2>How days are counted</h2>
<p>The countdown targets midnight at the start of your chosen date in your own time zone, and rounds partial days up — so on the day before an event it reads "1 day", not "0 days". Daylight-saving changes are handled by your device's clock.</p>
<h2>Ideas for using a countdown</h2>
<ul>
<li><strong>Exam preparation:</strong> divide your syllabus by the days left to set a daily target.</li>
<li><strong>Savings goals:</strong> pair it with the <a href="/calculators/savings-goal-calculator/">Savings Goal Calculator</a> for a trip or purchase.</li>
<li><strong>Events across countries:</strong> check the local time for everyone with the <a href="/calculators/timezone-converter/">Time Zone Converter</a>.</li>
</ul>
""",
    },
    {
        "path": "/calculators/timezone-converter/", "name": "Time Zone Converter",
        "short": "Convert a time between world time zones.",
        "cat": "calc", "group": "student", "appcat": "UtilitiesApplication",
        "kw": "time zone converter ist est pst utc gmt world clock meeting time",
        "title": "Time Zone Converter — IST, EST, PST, UTC | RealOnlineTools",
        "desc": "Convert any date and time between world time zones like IST, EST, PST, GMT and UTC. Daylight saving handled automatically. Free time zone converter.",
        "related": ["/calculators/date-difference-calculator/", "/calculators/countdown-calculator/", "/calculators/currency-converter/", "/calculators/unit-converter/"],
        "guide": """
<h2>How to convert time zones</h2>
<ol>
<li>Pick the date and time.</li>
<li>Choose the source time zone (your local zone is detected automatically).</li>
<li>Choose the target zone. The converted time and the hour difference appear instantly.</li>
</ol>
<h2>Daylight saving is handled for you</h2>
<p>Conversions use the IANA time-zone database built into your browser, so daylight saving time rules are applied for the exact date you choose. That matters: New York is UTC−5 in winter (EST) but UTC−4 in summer (EDT), so the gap between India and New York changes between 10½ and 9½ hours during the year.</p>
<h2>Common offsets from UTC</h2>
<ul>
<li>India (IST): UTC+5:30 — no daylight saving</li>
<li>London: UTC+0 (GMT) / UTC+1 (BST in summer)</li>
<li>New York: UTC−5 (EST) / UTC−4 (EDT)</li>
<li>Los Angeles: UTC−8 (PST) / UTC−7 (PDT)</li>
<li>Dubai: UTC+4 · Singapore: UTC+8 · Tokyo: UTC+9</li>
</ul>
<h2>Scheduling tip</h2>
<p>When inviting people across zones, always write the time with its zone ("3 PM IST / 9:30 AM GMT") and double-check dates near midnight — a meeting on Monday evening in California is already Tuesday morning in India.</p>
""",
    },
    {
        "path": "/calculators/currency-converter/", "name": "Currency Converter",
        "short": "Convert between world currencies with daily rates.",
        "cat": "calc", "group": "finance", "appcat": "FinanceApplication",
        "kw": "currency converter exchange rate usd inr eur gbp dollar rupee",
        "title": "Currency Converter — USD to INR, EUR & More | RealOnlineTools",
        "desc": "Convert between 150+ world currencies like USD, INR, EUR and GBP using daily-updated exchange rates. Fast, free currency converter with no sign-up.",
        "related": ["/calculators/gst-calculator/", "/calculators/timezone-converter/", "/calculators/unit-converter/", "/calculators/percentage-calculator/"],
        "guide": """
<h2>How to convert currency</h2>
<ol>
<li>Enter the amount.</li>
<li>Choose the currency you have and the currency you want.</li>
<li>The converted amount appears instantly.</li>
</ol>
<h2>Where the rates come from</h2>
<p>Rates are loaded from a free, open-source exchange-rate dataset that is refreshed daily. They are <strong>mid-market reference rates</strong> — the midpoint between buy and sell prices on global markets. Your browser downloads the rate table directly; the amounts you type are never sent anywhere.</p>
<h2>Why your bank's rate is different</h2>
<p>Banks, card networks and exchange counters add a margin to the mid-market rate, and some also charge a fixed fee. A typical card foreign-transaction markup is 2–3.5%, and airport exchange counters can be much higher. To estimate what you'll really pay, convert here, then add your bank's markup with the <a href="/calculators/percentage-calculator/">Percentage Calculator</a>.</p>
<h2>Tips when spending abroad</h2>
<ul>
<li>If a card machine asks whether to pay in your home currency or the local currency, choose <strong>local</strong> — "dynamic currency conversion" usually uses a worse rate.</li>
<li>Compare forex cards and zero-markup cards before a long trip.</li>
<li>For large transfers, compare the final amount received, not just the advertised fee.</li>
</ul>
""",
    },
    {
        "path": "/calculators/gpa-calculator/", "name": "GPA Calculator",
        "short": "Credit-weighted GPA on 4.0 or 10-point scale.",
        "cat": "calc", "group": "student", "appcat": "EducationalApplication",
        "kw": "gpa calculator grade point average 4.0 scale 10 point credits semester",
        "related": ["/calculators/cgpa-calculator/", "/calculators/percentage-to-grade-converter/", "/calculators/percentage-calculator/", "/text-tools/word-counter/"],
        "guide": """
<h2>How to calculate your GPA</h2>
<ol>
<li>Choose the <strong>4.0</strong> or <strong>10-point</strong> grading scale.</li>
<li>Add a row for each course and enter its credits (credit hours).</li>
<li>Select the grade you earned. Your weighted GPA updates as you go.</li>
</ol>
<h2>GPA formula</h2>
<p><strong>GPA = Σ (grade points × credits) ÷ Σ credits</strong></p>
<p>Each course's grade points are multiplied by its credits, added together, and divided by the total credits. A 4-credit course therefore counts twice as much as a 2-credit course.</p>
<h2>Worked example (4.0 scale)</h2>
<ul>
<li>Calculus, 4 credits, A (4.0) → 16.0</li>
<li>Physics, 3 credits, B+ (3.3) → 9.9</li>
<li>English, 2 credits, A− (3.7) → 7.4</li>
</ul>
<p>Total = 33.3 grade points ÷ 9 credits = <strong>3.70 GPA</strong>.</p>
<h2>GPA vs CGPA</h2>
<p>GPA usually refers to one semester or term. CGPA (cumulative GPA) combines all semesters so far. To combine several semesters, use the <a href="/calculators/cgpa-calculator/">CGPA Calculator</a>. Grade-point values differ between universities, so always check your institution's official scale.</p>
""",
    },
    {
        "path": "/calculators/cgpa-calculator/", "name": "CGPA Calculator",
        "short": "Cumulative GPA across all semesters.",
        "cat": "calc", "group": "student", "appcat": "EducationalApplication",
        "kw": "cgpa calculator cumulative sgpa semester cgpa to percentage 10 point",
        "title": "CGPA Calculator — Cumulative GPA from SGPA | RealOnlineTools",
        "desc": "Calculate your CGPA from semester grades and credits, and learn how to convert CGPA to percentage. Free credit-weighted CGPA calculator for students.",
        "related": ["/calculators/gpa-calculator/", "/calculators/percentage-to-grade-converter/", "/calculators/percentage-calculator/", "/calculators/age-calculator/"],
        "guide": """
<h2>How to calculate CGPA</h2>
<ol>
<li>Add a row for each course or semester.</li>
<li>Enter its credits and the grade points (or SGPA) earned.</li>
<li>Your credit-weighted CGPA is calculated instantly.</li>
</ol>
<h2>CGPA formula</h2>
<p><strong>CGPA = Σ (credits × grade points) ÷ Σ credits</strong></p>
<p>Example: semester 1 — 22 credits, SGPA 8.2; semester 2 — 24 credits, SGPA 7.6. CGPA = (22 × 8.2 + 24 × 7.6) ÷ 46 = (180.4 + 182.4) ÷ 46 = <strong>7.89</strong>. Note that a simple average of the SGPAs (7.9) is slightly different, because semesters with more credits carry more weight.</p>
<h2>How to convert CGPA to percentage</h2>
<p>There is no single universal formula — always use the one printed on your marksheet or published by your university. Common conventions in India:</p>
<ul>
<li><strong>CBSE (10-point scale):</strong> percentage ≈ CGPA × 9.5. So 8.4 CGPA ≈ 79.8%.</li>
<li><strong>Many universities (e.g. VTU and others):</strong> percentage = (CGPA − 0.75) × 10. So 8.4 CGPA = 76.5%.</li>
<li><strong>Some institutions</strong> simply use CGPA × 10.</li>
</ul>
<p>Once you have a percentage, the <a href="/calculators/percentage-to-grade-converter/">Percentage to Grade Converter</a> maps it to a letter grade.</p>
""",
    },
    {
        "path": "/calculators/percentage-to-grade-converter/", "name": "Percentage to Grade Converter",
        "short": "Convert exam percentage to a letter grade.",
        "cat": "calc", "group": "student", "appcat": "EducationalApplication",
        "kw": "percentage to grade letter grade marks to grade a b c gpa",
        "title": "Percentage to Letter Grade Converter (A+ to F Chart)",
        "desc": "Convert a percentage score to a letter grade (A+, A, B+ … F) instantly, with a full percentage-to-grade chart and GPA points. Free grade converter.",
        "related": ["/calculators/percentage-calculator/", "/calculators/gpa-calculator/", "/calculators/cgpa-calculator/", "/text-tools/word-counter/"],
        "guide": """
<h2>How to convert a percentage to a grade</h2>
<ol>
<li>Enter your score as a percentage (0–100).</li>
<li>The matching letter grade and its band appear instantly.</li>
</ol>
<p>Only have raw marks? Convert first: marks ÷ maximum marks × 100. For example 412 out of 500 = 82.4%. The <a href="/calculators/percentage-calculator/">Percentage Calculator</a> does this for you.</p>
<h2>Percentage to letter grade chart</h2>
<p>This is the standard US-style scale the converter uses:</p>
<ul>
<li><strong>A+</strong> 97–100% · <strong>A</strong> 93–96% · <strong>A−</strong> 90–92%</li>
<li><strong>B+</strong> 87–89% · <strong>B</strong> 83–86% · <strong>B−</strong> 80–82%</li>
<li><strong>C+</strong> 77–79% · <strong>C</strong> 73–76% · <strong>C−</strong> 70–72%</li>
<li><strong>D+</strong> 67–69% · <strong>D</strong> 60–66%</li>
<li><strong>F</strong> below 60%</li>
</ul>
<p>Example: 12 out of 20 is 60%, which is a D. 88% is a B+.</p>
<h2>Why grading scales differ</h2>
<p>There is no single worldwide grading scale. A US-style scale typically treats 90%+ as an A and below 60% as an F, while Indian boards and universities use their own bands (for example O, A+, A, B+…) and many apply relative grading based on how the whole class performed. The converter uses a common standard scale — always confirm against your school or university's official scheme before quoting a grade on an application.</p>
<h2>Grades, GPA and CGPA</h2>
<p>Letter grades are often converted into grade points to compute a GPA. Once you know your grade for each subject, use the <a href="/calculators/gpa-calculator/">GPA Calculator</a> for a semester and the <a href="/calculators/cgpa-calculator/">CGPA Calculator</a> for your cumulative result.</p>
""",
    },
    {
        "path": "/calculators/sensitivity-converter/", "name": "Game Sensitivity Converter",
        "short": "Recommended in-game sensitivity by device & scope.",
        "cat": "calc", "group": "gaming", "appcat": "GameApplication",
        "kw": "sensitivity converter bgmi pubg free fire gyro ads scope settings gaming fps",
        "title": "Game Sensitivity Settings Generator (Gyro, ADS) | RealOnlineTools",
        "desc": "Generate recommended camera, ADS, scope and gyro sensitivity settings for mobile shooters based on your device tier and play style. Free and instant.",
        "h1": "Game Sensitivity Settings Generator",
        "related": ["/calculators/kd-ratio-calculator/", "/calculators/random-number-generator/", "/calculators/percentage-calculator/", "/calculators/unit-converter/"],
    },
]

TOOLS.append({
    "path": "/calculators/kd-ratio-calculator/", "name": "K/D Ratio Calculator",
    "short": "K/D, KDA, win rate & kills needed for a target.",
    "cat": "calc", "group": "gaming", "appcat": "GameApplication",
    "kw": "kd ratio kill death kda win rate calculator gaming cod bgmi valorant fortnite",
    "related": ["/calculators/sensitivity-converter/", "/calculators/percentage-calculator/", "/calculators/random-number-generator/", "/calculators/fraction-calculator/"],
    "guide": """
<h2>How to calculate your K/D ratio</h2>
<ol>
<li>Enter your total <strong>kills</strong> and <strong>deaths</strong> from your in-game career or match stats.</li>
<li>Optionally add <strong>assists</strong> for KDA, and <strong>matches</strong> and <strong>wins</strong> for win rate and kills per match.</li>
<li>Set a <strong>target K/D</strong> to see how many kills you need to reach it.</li>
</ol>
<h2>Formulas</h2>
<ul>
<li><strong>K/D</strong> = kills ÷ deaths. 1,250 kills and 500 deaths → <strong>2.50</strong>.</li>
<li><strong>KDA</strong> = (kills + assists) ÷ deaths.</li>
<li><strong>Win rate</strong> = wins ÷ matches × 100.</li>
<li><strong>Kills needed for a target K/D</strong> = target × deaths − current kills, assuming no extra deaths. From 1,250/500, reaching 3.0 takes 3.0 × 500 − 1,250 = <strong>250 kills</strong> without dying.</li>
</ul>
<h2>Why your K/D moves so slowly</h2>
<p>Career K/D is an average over every match you have ever played. With 500 deaths on record, even a great 5-kill, 1-death match only nudges a 2.50 K/D to about 2.51. To raise it meaningfully, focus on reducing deaths — playing positions you can hold, trading less, and disengaging from losing fights — rather than chasing kills.</p>
<h2>What counts as a good K/D?</h2>
<p>Around 1.0 is average in most shooters, 1.5 is above average, 2.0+ is strong and 3.0+ is rare. In battle royales such as BGMI, PUBG and Fortnite, K/D is usually calculated per match death, so it often runs higher than in respawn modes. Fine-tune your aim settings with the <a href="/calculators/sensitivity-converter/">Sensitivity Converter</a>.</p>
""",
})

# Pages that are not tools but should get related/schema treatment skipped.
NOINDEX_PATHS = set()

# --------------------------------------------------------------------------
# Long-tail landing pages generated from the Image Compressor template.
# Each has unique copy; all share the real compressor with a preset target.
# --------------------------------------------------------------------------
COMPRESS_LANDINGS = [
    {
        "kb": 20,
        "path": "/image-tools/compress-image-to-20kb/",
        "name": "Compress Image to 20KB",
        "title": "Compress Image to 20KB Online Free (JPG, PNG) | RealOnlineTools",
        "desc": "Compress a photo or signature to under 20KB for online application forms. Free, instant and private — images never leave your device. JPG, PNG, WebP.",
        "h1": "Compress Image to 20KB",
        "intro": "Reduce any photo or scanned signature to 20 KB or less — the limit many online application forms use.",
        "guide": """
<h2>How to compress an image to 20KB</h2>
<ol>
<li>Drop your photo or signature scan into the box above. The 20 KB target is already set.</li>
<li>Leave the format on <strong>JPG</strong> — most forms that ask for 20 KB expect a JPG/JPEG.</li>
<li>Click <strong>Process &amp; Download</strong>. Check the result size shown under the button.</li>
</ol>
<h2>Where a 20KB limit is common</h2>
<p>Many online application portals — competitive-exam registrations, scholarship forms, university admissions and some government services — cap <strong>signature uploads at around 10–20 KB</strong> and sometimes photographs at 20–50 KB. Always read your form's instructions for the exact limits, pixel dimensions and file type, because they differ between portals.</p>
<h2>Tips for a sharp 20KB image</h2>
<ul>
<li><strong>Crop first.</strong> Remove empty margins with the <a href="/image-tools/image-cropper/">Image Cropper</a> — fewer pixels means better quality at the same size.</li>
<li><strong>Resize to the required dimensions.</strong> If the form asks for, say, 140×60 px for a signature, set that with the <a href="/image-tools/image-resizer/">Image Resizer</a>; a small image easily fits in 20 KB.</li>
<li><strong>Signatures:</strong> sign with a dark pen on plain white paper and photograph in good light — high contrast compresses far better than grey, shadowy scans.</li>
<li><strong>Not getting under 20 KB?</strong> Enter a smaller max width (e.g. 600 px) in the manual settings and try again.</li>
</ul>
""",
        "faq": [
            ("How do I reduce a photo to 20KB without losing quality?", "Crop away empty background, resize the image to the pixel size your form needs, then compress it to 20KB as a JPG. Smaller dimensions let the compressor keep higher quality within the 20KB limit."),
            ("Is it safe to compress my ID photo or signature here?", "Yes. Compression runs entirely inside your web browser. Your photo or signature is never uploaded to any server."),
            ("Why is my compressed file slightly different from 20KB?", "The compressor searches for the best quality that stays at or under your target, so the result is usually a little below 20KB. If it cannot reach the target at the current dimensions, reduce the max width and try again."),
        ],
    },
    {
        "kb": 50,
        "path": "/image-tools/compress-image-to-50kb/",
        "name": "Compress Image to 50KB",
        "title": "Compress Image to 50KB Online Free (JPG) | RealOnlineTools",
        "desc": "Reduce photo size to 50KB or less for exam forms, job portals and ID uploads. Free online image compressor — private, instant, no sign-up, no uploads.",
        "h1": "Compress Image to 50KB",
        "intro": "Shrink passport photos, ID photos and documents to 50 KB or less in seconds — right in your browser.",
        "guide": """
<h2>How to compress a photo to 50KB</h2>
<ol>
<li>Drop your image into the box above — the 50 KB target is preset.</li>
<li>Keep the output as <strong>JPG</strong> unless your form says otherwise.</li>
<li>Click <strong>Process &amp; Download</strong>, then confirm the final size shown under the button.</li>
</ol>
<h2>Where a 50KB limit shows up</h2>
<p>A 50 KB ceiling is common for <strong>passport-size photographs</strong> on exam registrations, recruitment portals, scholarship and admission forms, and various online government services. Some forms also specify a minimum size (e.g. "between 20 KB and 50 KB") and fixed pixel dimensions — check the instructions on your form before uploading.</p>
<h2>Getting the best quality at 50KB</h2>
<ul>
<li><strong>Use the right dimensions.</strong> A passport-style photo rarely needs to be larger than 300–600 px wide. Resize with the <a href="/image-tools/image-resizer/">Image Resizer</a> first.</li>
<li><strong>Crop to the face and shoulders</strong> with the <a href="/image-tools/image-cropper/">Image Cropper</a>; plain light backgrounds compress best.</li>
<li><strong>Too small?</strong> If a form needs a minimum of 20 KB and your file came out smaller, raise the target or the max width.</li>
<li><strong>Need multiple files?</strong> Drop them all at once — every image is compressed to 50 KB and downloaded in a ZIP.</li>
</ul>
""",
        "faq": [
            ("How can I compress a JPG to 50KB?", "Upload the JPG above. The target is already set to 50KB, so just click Process & Download. The tool lowers quality step by step, and if needed the dimensions, until the file fits."),
            ("Can I compress a photo to 50KB on my phone?", "Yes. The compressor works in mobile browsers on Android and iPhone. Tap the upload box to pick a photo from your gallery or camera."),
            ("Will my photo be uploaded to a server?", "No. All compression happens locally in your browser, so your photo never leaves your device."),
        ],
    },
    {
        "kb": 100, "min_kb": 50, "label": "50–100KB",
        "path": "/image-tools/compress-image-50kb-to-100kb/",
        "name": "Compress Image to 50–100KB",
        "title": "Compress Photo Between 50KB and 100KB (JPG) | RealOnlineTools",
        "desc": "Get a photo or JPG between 50KB and 100KB for forms that set a minimum and maximum size. Shrinks big photos and enlarges small ones. Free, private.",
        "h1": "Compress or Resize a Photo to 50–100KB",
        "intro": "For forms that need a file between 50 KB and 100 KB: large photos are compressed down, small ones are enlarged up to the minimum.",
        "guide": """
<h2>How to get an image between 50KB and 100KB</h2>
<ol>
<li>Drop your photo above. The range is preset: minimum 50 KB, maximum 100 KB.</li>
<li>Keep the format as <strong>JPG</strong>, which is what most application forms expect.</li>
<li>Click <strong>Process &amp; Download</strong> and check the size shown under the button — it should read between 50 KB and 100 KB.</li>
</ol>
<h2>Why forms ask for a minimum size</h2>
<p>Many recruitment, exam and admission portals specify a range such as "photo size: 50 KB to 100 KB". The maximum keeps uploads small; the minimum stops people uploading tiny, blurry images that can't be used for identification. A typical compressor only makes files smaller, so a photo that is already 30 KB gets rejected as too small.</p>
<h2>How the tool handles both cases</h2>
<ul>
<li><strong>Photo too big</strong> (e.g. a 3 MB phone photo): it is compressed to the best quality that fits under 100 KB.</li>
<li><strong>Photo too small</strong> (e.g. a 25 KB scan): JPEG quality is raised first, then the pixel dimensions are enlarged step by step until the file reaches 50 KB, never going over 100 KB.</li>
</ul>
<p>Enlarging cannot add detail that wasn't in the original, so start from the best-quality photo you have. If the form also specifies pixel dimensions, set those with the <a href="/image-tools/image-resizer/">Image Resizer</a> first.</p>
""",
        "faq": [
            ("How do I convert a photo to between 50KB and 100KB?", "Upload it above with the preset 50–100KB range and click Process & Download. Large photos are compressed below 100KB and small photos are enlarged until they reach at least 50KB."),
            ("How can I increase a JPG file size to 50KB?", "Upload the small JPG here. The tool raises the JPEG quality and, if needed, enlarges the image until the file is at least 50KB while staying under 100KB."),
            ("Is my photo uploaded anywhere?", "No. Everything runs in your browser, so your photo never leaves your device."),
        ],
    },
    {
        "kb": 200, "min_kb": 50, "label": "50–200KB",
        "path": "/image-tools/compress-image-50kb-to-200kb/",
        "name": "Compress Image Between 50KB and 200KB",
        "title": "Resize Image to 50KB–200KB Online Free (JPG) | RealOnlineTools",
        "desc": "Get a photo between 50KB and 200KB for online forms. Shrinks large images below 200KB and boosts small ones above 50KB. Free, private, no uploads.",
        "h1": "Compress Image Between 50KB and 200KB",
        "intro": "Make any photo land between 50 KB and 200 KB — big photos are compressed, tiny ones are enlarged until they pass the 50 KB minimum.",
        "guide": """
<h2>How to make an image between 50KB and 200KB</h2>
<ol>
<li>Drop your photo into the box above. The range is already set: at least 50 KB, at most 200 KB.</li>
<li>Keep the output format on <strong>JPG</strong> unless your form asks for PNG.</li>
<li>Click <strong>Process &amp; Download</strong>. The result line shows the original and new size, and warns you if either limit could not be met.</li>
</ol>
<h2>Why forms ask for a size range</h2>
<p>Some upload portals reject files that are too <em>small</em> as well as too large, because a tiny file usually means a blurry, low-resolution photo. A range such as <strong>50–200 KB</strong> leaves enough room for a clear passport-style photo or a scanned document page while keeping the portal's storage small. Check your form for pixel dimensions too: if it asks for a specific size, set it first with the <a href="/image-tools/image-resizer/">Image Resizer</a>.</p>
<h2>What happens to a photo under 50KB?</h2>
<p>Instead of failing, the tool raises the JPG quality and, if needed, the pixel dimensions until the file passes 50 KB without going over 200 KB. This cannot add real detail that was not in the original, but it produces a file the portal will accept. For the sharpest result, start from the original photo rather than a copy that was already compressed.</p>
""",
        "faq": [
            ("How do I reduce a photo from 2MB to under 200KB?", "Drop it into this page and click Process & Download. The tool lowers the JPG quality step by step, and shrinks the pixel dimensions only if needed, until the file is at most 200KB."),
            ("My image is only 30KB but the form needs at least 50KB. What can I do?", "Use this page anyway. Small images are re-encoded at higher quality and, if necessary, enlarged slightly until they pass 50KB while staying under 200KB."),
            ("Are my photos uploaded anywhere?", "No. All compression happens inside your browser, so your photos never leave your device."),
        ],
    },
    {
        "kb": 100,
        "path": "/image-tools/compress-image-to-100kb/",
        "name": "Compress Image to 100KB",
        "title": "Compress Image to 100KB Online Free | RealOnlineTools",
        "desc": "Compress JPG, PNG or WebP images to 100KB or less for applications, email and websites. Bulk compression, private and free — nothing is uploaded.",
        "h1": "Compress Image to 100KB",
        "intro": "Get any image under 100 KB while keeping it sharp — ideal for application documents, email and web pages.",
        "guide": """
<h2>How to compress an image to 100KB</h2>
<ol>
<li>Drop one or more images above — the 100 KB target is preset.</li>
<li>Choose <strong>JPG</strong> for maximum compatibility or <strong>WebP</strong> for the best quality per KB on websites.</li>
<li>Click <strong>Process &amp; Download</strong>. Several files are bundled into a ZIP.</li>
</ol>
<h2>When 100KB is the target</h2>
<ul>
<li><strong>Application documents:</strong> scanned certificates, mark sheets and ID cards on job, visa and admission portals frequently have 100 KB–200 KB limits.</li>
<li><strong>Websites and blogs:</strong> keeping content images around or below 100 KB helps pages load fast, which improves user experience and Core Web Vitals.</li>
<li><strong>Email and chat:</strong> small attachments send quickly on slow connections.</li>
</ul>
<h2>Tips for documents and screenshots</h2>
<ul>
<li><strong>Documents:</strong> a width of 1000–1400 px keeps text readable at 100 KB. Set it in the manual "Max Width/Height" field.</li>
<li><strong>Screenshots with lots of flat colour</strong> may compress better as WebP or PNG — try both.</li>
<li><strong>Multi-page documents?</strong> Combine the pages into one file with the <a href="/pdf-tools/pdf-merger/">PDF Merger</a> after compressing.</li>
</ul>
""",
        "faq": [
            ("How do I reduce image size to 100KB?", "Upload your image above and click Process & Download. The 100KB target is preset. The tool finds the highest quality that fits under 100KB and lowers the resolution only if it has to."),
            ("Can I compress several images to 100KB at once?", "Yes. Select or drop multiple images and each one is compressed to 100KB or less. They download together in a single ZIP file."),
            ("Does compressing to 100KB reduce quality?", "Some quality is traded for size, but most photos look nearly identical at 100KB. This is especially true once they are resized to a sensible width like 1200–1600 pixels."),
        ],
    },
    {
        "kb": 200,
        "path": "/image-tools/compress-image-to-200kb/",
        "name": "Compress Image to 200KB",
        "title": "Compress Image to 200KB Online Free | RealOnlineTools",
        "desc": "Reduce JPG, PNG and WebP images to under 200KB with near-original quality. Free bulk image compressor that runs in your browser — no uploads.",
        "h1": "Compress Image to 200KB",
        "intro": "Reduce large phone photos to under 200 KB while keeping them crisp enough for print previews and full-screen viewing.",
        "guide": """
<h2>How to compress an image to 200KB</h2>
<ol>
<li>Drop your photos above — the 200 KB target is preset.</li>
<li>Pick JPG (universal) or WebP (smaller files for websites).</li>
<li>Click <strong>Process &amp; Download</strong>. Multiple photos are zipped together.</li>
</ol>
<h2>Why 200KB is a sweet spot</h2>
<p>Modern phones produce 3–8 MB photos. At 200 KB, a photo resized to around 1600–2000 px wide still looks excellent on laptops and phones, yet it is 15–40× smaller. That makes it the size many <strong>job portals, visa and immigration forms, marketplaces and CMS platforms</strong> ask for, and a good target for product photos on online stores.</p>
<h2>Tips</h2>
<ul>
<li><strong>Product photos:</strong> WebP at 200 KB usually beats JPG at the same size — check your platform accepts it.</li>
<li><strong>Privacy:</strong> phone photos can contain GPS location. Strip it with the <a href="/image-tools/exif-remover/">EXIF Remover</a> before posting publicly.</li>
<li><strong>Need an exact pixel size too?</strong> Use the <a href="/image-tools/image-resizer/">Image Resizer</a> first, then compress.</li>
</ul>
""",
        "faq": [
            ("How do I compress a photo to 200KB?", "Upload your photo above and click Process & Download. The 200KB target is preset, and the compressor finds the best quality that fits."),
            ("Is 200KB good quality for a photo?", "Yes. At around 1600–2000 pixels wide, a 200KB JPG or WebP looks sharp on phones and laptops while loading quickly."),
            ("Do you keep a copy of my images?", "No. The images are processed in your browser and are never uploaded, stored or seen by anyone else."),
        ],
    },
]


# Resizer landing pages: generated from the Image Resizer page with a preset size.
RESIZE_LANDINGS = [
    {
        "w": 512, "h": 512, "fit": "cover",
        "path": "/image-tools/resize-image-to-512x512/",
        "name": "Resize Image to 512×512",
        "title": "Resize Image to 512×512 Pixels Online Free | RealOnlineTools",
        "desc": "Resize any photo to exactly 512×512 px. Crop to fill or pad to fit, keep JPG, PNG or WebP. For icons, avatars, stickers and AI datasets. No uploads.",
        "h1": "Resize Image to 512×512 Pixels",
        "intro": "Turn any photo into an exact 512 × 512 px square. Choose crop-to-fill or fit-with-padding, then download.",
        "kw": "resize image 512x512 512 x 512 pixels square icon avatar sticker app icon dataset",
        "guide": """
<h2>How to resize an image to 512×512</h2>
<ol>
<li>Drop your image into the box above. Width and height are already set to 512 px.</li>
<li>Pick how a non-square photo should fit: <strong>Crop to fill</strong> trims the edges so the square is full, <strong>Fit inside</strong> keeps the whole picture and pads the sides, and <strong>Stretch</strong> forces it (and may distort faces).</li>
<li>Choose a format. Use <strong>PNG</strong> to keep transparency for logos and stickers, or <strong>JPG</strong> for a smaller photo.</li>
<li>Click <strong>Resize &amp; Download</strong>. The file name ends in <code>512x512</code> so you can find it later.</li>
</ol>
<h2>Where 512×512 is used</h2>
<ul>
<li><strong>App and web icons:</strong> PWA manifests and many app stores ask for a 512 px square icon. For browser favicons, use the <a href="/image-tools/favicon-generator/">Favicon Generator</a>, which makes every size at once.</li>
<li><strong>Stickers and avatars:</strong> messaging apps and community platforms commonly use 512 px squares for stickers, emojis and profile images.</li>
<li><strong>Machine-learning datasets:</strong> many image models are trained on 512×512 squares, so training images are often cropped to that size first.</li>
</ul>
<p>Need a round profile picture? Crop it in the <a href="/image-tools/image-cropper/">Image Cropper</a> with the Circle option, which exports a transparent PNG.</p>
""",
        "faq": [
            ("Will resizing to 512×512 stretch my photo?", "Not with the default Crop to fill option. It keeps the original proportions and trims whatever does not fit the square. Choose Fit inside if you would rather keep the whole picture and add padding."),
            ("Does a 512×512 PNG keep transparency?", "Yes. Choose PNG or WebP as the format and transparent areas stay transparent. JPG cannot store transparency, so transparent areas become white."),
            ("Are my images uploaded to a server?", "No. Resizing happens entirely in your browser, so your images never leave your device."),
        ],
    },
]
