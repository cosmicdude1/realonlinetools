/**
 * Shared JS Utilities for Real Online Tools
 */

// Global self-initializing text-fitter for result numbers
document.addEventListener('DOMContentLoaded', () => {
  const resultElements = document.querySelectorAll('.result-number');
  resultElements.forEach(element => {
    // Initial run
    fitTextToContainer(element);

    // Watch for future changes to the text content
    const observer = new MutationObserver(() => {
      // Disconnect observer temporarily to prevent infinite loop when modifying text
      observer.disconnect();
      
      fitTextToContainer(element);
      pulseUpdate(element);
      
      // Reconnect observer
      observer.observe(element, { childList: true, characterData: true, subtree: true });
    });
    
    observer.observe(element, { childList: true, characterData: true, subtree: true });
  });
});

/**
 * Parses a formatted number string (e.g. "$5,000,000,000.50%") into its numeric value
 * and surrounding prefix/suffix formatting.
 */
function parseFormattedNumber(text) {
  const clean = text.replace(/,/g, '').trim();
  if (!clean) return { prefix: '', val: 0, suffix: '', isValid: false };

  // Find prefix (any non-numeric, non-minus characters at start)
  const prefixMatch = clean.match(/^[^0-9\-]+/);
  const prefix = prefixMatch ? prefixMatch[0] : "";
  
  // Find suffix (any non-numeric characters at end)
  const suffixMatch = clean.match(/[^0-9]+$/);
  const suffix = suffixMatch ? suffixMatch[0] : "";
  
  // Extract number part
  const numPart = clean.substring(prefix.length, clean.length - suffix.length);
  const val = parseFloat(numPart);
  
  return { prefix, val, suffix, isValid: !isNaN(val) };
}

/**
 * Abbreviates a raw number to a compact suffix format (K, M, B, T, Qa)
 */
function abbreviateNumber(num) {
  if (num === 0) return "0";
  const K = 1000;
  const M = 1000000;
  const B = 1000000000;
  const T = 1000000000000;
  const Q = 1000000000000000;
  
  const absNum = Math.abs(num);
  const sign = num < 0 ? "-" : "";
  let formatted = "";
  
  if (absNum >= Q) {
    formatted = (absNum / Q).toFixed(1) + "Qa";
  } else if (absNum >= T) {
    formatted = (absNum / T).toFixed(1) + "T";
  } else if (absNum >= B) {
    formatted = (absNum / B).toFixed(1) + "B";
  } else if (absNum >= M) {
    formatted = (absNum / M).toFixed(1) + "M";
  } else if (absNum >= K) {
    formatted = (absNum / K).toFixed(1) + "K";
  } else {
    // Return original formatting style if it is small
    return num.toLocaleString();
  }
  
  // Remove trailing .0, e.g. "5.0T" -> "5T"
  return sign + formatted.replace(/\.0([TBMK]|Qa)$/, '$1');
}

/**
 * Dynamically fits text to its container by reducing the font size in steps.
 * If it still overflows at the minimum size (28px), it abbreviates the number.
 */
function fitTextToContainer(element) {
  if (!element) return;

  // Retrieve or store the original text to prevent loss of information
  let originalText = element.getAttribute('data-original');
  const currentText = element.textContent.trim();

  // If there's no data-original or if the calculator script just wrote a new value
  // (we detect this if the text is different from our last known abbreviated/resized text)
  const lastState = element.getAttribute('data-last-state');
  if (!originalText || currentText !== lastState) {
    originalText = currentText;
    element.setAttribute('data-original', originalText);
  }

  // Restore the original text to measure it fresh
  element.textContent = originalText;

  // Temporarily force single line styles for accurate width measurement
  const originalWhiteSpace = element.style.whiteSpace;
  const originalDisplay = element.style.display;
  element.style.whiteSpace = 'nowrap';
  element.style.display = 'inline-block';

  // Calculate available width inside the parent card
  const parent = element.parentElement;
  const computedStyle = window.getComputedStyle(parent);
  const paddingLeft = parseFloat(computedStyle.paddingLeft) || 0;
  const paddingRight = parseFloat(computedStyle.paddingRight) || 0;
  const availableWidth = parent.clientWidth - paddingLeft - paddingRight;

  // Reset font size to let the default CSS apply (maximum size)
  element.style.fontSize = '';

  const minSize = 28;
  const startSize = parseFloat(window.getComputedStyle(element).fontSize) || 96;

  if (availableWidth > 0) {
    // Step 1: Compute fitting font-size in O(1) to avoid multi-step reflow loops
    shrinkToFit(element, availableWidth, startSize, minSize);

    // Step 2: If it still overflows at the minimum font size, apply abbreviation
    if (element.scrollWidth > availableWidth) {
      const parsed = parseFormattedNumber(originalText);
      if (parsed.isValid) {
        const abbrValue = abbreviateNumber(parsed.val);
        element.textContent = parsed.prefix + abbrValue + parsed.suffix;

        // Reset font size back to maximum for the short abbreviated text
        element.style.fontSize = '';
        const abbrStartSize = parseFloat(window.getComputedStyle(element).fontSize) || startSize;
        shrinkToFit(element, availableWidth, abbrStartSize, minSize);
      }
    }
  }

  // Save the final text content state to distinguish it from calculator updates
  element.setAttribute('data-last-state', element.textContent);

  // Restore original display styles
  element.style.whiteSpace = originalWhiteSpace;
  element.style.display = originalDisplay;
}

/**
 * Estimates the target font size in one ratio step instead of stepping -2px per reflow,
 * falling back to at most 1-2 fine corrections if subpixel kerning overflows slightly.
 */
function shrinkToFit(element, availableWidth, startSize, minSize) {
  const initialWidth = element.scrollWidth;
  if (initialWidth <= availableWidth || initialWidth <= 0) return;

  let targetSize = Math.max(
    minSize,
    Math.min(startSize, Math.floor((startSize * availableWidth) / initialWidth))
  );
  element.style.fontSize = targetSize + 'px';

  while (element.scrollWidth > availableWidth && targetSize > minSize) {
    targetSize = Math.max(minSize, targetSize - 2);
    element.style.fontSize = targetSize + 'px';
  }
}

/**
 * Calculates the exact difference in years, months, and days between two dates.
 */
function calculateDateDifference(startDate, endDate) {
  const start = new Date(startDate);
  const end = new Date(endDate);

  if (isNaN(start.getTime()) || isNaN(end.getTime())) {
    return { error: true, message: "Invalid Date" };
  }

  let isSwapped = false;
  let d1 = start;
  let d2 = end;
  if (start > end) {
    d1 = end;
    d2 = start;
    isSwapped = true;
  }

  let years = d2.getFullYear() - d1.getFullYear();
  let months = d2.getMonth() - d1.getMonth();
  let days = d2.getDate() - d1.getDate();

  if (days < 0) {
    const prevMonth = new Date(d2.getFullYear(), d2.getMonth(), 0);
    days += prevMonth.getDate();
    months -= 1;
  }

  if (months < 0) {
    months += 12;
    years -= 1;
  }

  const totalDays = Math.floor(Math.abs(end.getTime() - start.getTime()) / (24 * 60 * 60 * 1000));

  return {
    years,
    months,
    days,
    totalDays,
    isSwapped,
    error: false
  };
}

/**
 * Calculates the days until the next birthday/anniversary.
 */
function daysUntilNextBirthday(dob, baseDate) {
  const birth = new Date(dob);
  const base = new Date(baseDate);
  
  if (isNaN(birth.getTime()) || isNaN(base.getTime())) return null;

  const nextBday = new Date(base.getFullYear(), birth.getMonth(), birth.getDate());

  if (nextBday < base) {
    nextBday.setFullYear(base.getFullYear() + 1);
  }

  const diffMs = nextBday.getTime() - base.getTime();
  return Math.ceil(diffMs / (24 * 60 * 60 * 1000));
}

/**
 * Triggers a scale/fade animation on the provided element by toggling a CSS class.
 */
function pulseUpdate(element) {
  if (!element) return;
  element.classList.remove('pulse-animate');
  // Force a browser reflow to re-trigger the CSS keyframe animation
  void element.offsetWidth;
  element.classList.add('pulse-animate');
}
