/* This code is inserted into a standalone viewer script. No file or network APIs in the parser. */
const comparisonCsvHeader = 'model_label,fy_start,fy_end,n,accuracy,macro_f1,mae_usd,r2';
const comparisonCsvMaxBytes = 65536;
const comparisonCsvMaxRows = 100;

function splitComparisonCsvLine(line) {
  // One physical line only. Quoted fields permit commas and doubled quotes.
  const fields = [];
  let i = 0;
  while (i <= line.length) {
    let value = '';
    if (line[i] === '"') {
      let closed = false;
      i++;
      while (i < line.length) {
        const c = line[i++];
        if (c !== '"') value += c;
        else if (line[i] === '"') { value += '"'; i++; }
        else { closed = true; break; }
      }
      if (!closed || (i < line.length && line[i] !== ',')) throw Error('Malformed quoted field.');
    } else {
      const next = line.indexOf(',', i);
      const end = next === -1 ? line.length : next;
      value = line.slice(i, end);
      if (value.includes('"')) throw Error('Malformed unquoted field.');
      i = end;
    }
    fields.push(value);
    if (i === line.length) break;
    i++;  // comma; preserve a trailing empty field
  }
  return fields;
}

function parseComparisonCsv(text) {
  if (typeof text !== 'string' || new TextEncoder().encode(text).byteLength > comparisonCsvMaxBytes)
    throw Error('Choose a UTF-8 CSV no larger than 64 KiB.');
  const normalized = text.replace(/^\uFEFF/, '').replace(/\r\n/g, '\n').replace(/\n$/, '');
  if (/[\x00-\x09\x0B-\x1F\x7F\uFEFF]/.test(normalized)) throw Error('Unsupported control character.');
  const [header, ...lines] = normalized.split('\n');
  if (header !== comparisonCsvHeader) throw Error('Use exactly the displayed aggregate header; no case or outcome columns.');
  if (!lines.length || lines.length > comparisonCsvMaxRows) throw Error('Provide 1–100 aggregate rows.');
  const keys = new Set();
  return lines.map((line, i) => {
    const fail = message => { throw Error('Row '+(i+2)+': '+message); };
    if (line.length > 256) fail('Row is too long.');
    let fields;
    try { fields = splitComparisonCsvLine(line); } catch (err) { fail(err.message); }
    if (fields.length !== 8) fail('Expected exactly eight columns.');
    const [model_label, start, end, count, ...cells] = fields;
    if (!/^[A-Za-z][A-Za-z0-9 ,()+._-]{0,59}$/.test(model_label) ||
        /\d{4}|\b(?:DR|EM|FM)\s*[-_ ]?\s*\d+\b|\b(?:\d{1,2}[.-]){2}\d{1,2}\b/i.test(model_label) ||
        model_label.trim() !== model_label)
      fail('Use a short plain model name only, without case IDs or dates.');
    const fy = s => /^20(?:1[0-9]|2[0-4])$/.test(s);
    if (!fy(start) || !fy(end) || Number(start) > Number(end))
      fail('Use a valid inclusive FY2010–FY2024 range. Later years are not accepted.');
    if (!/^[1-9]\d{0,7}$/.test(count) || Number(count) < 2)
      fail('Provide a cohort size between 2 and 99,999,999, not a case row.');
    const dec = /^-?(?:0|[1-9]\d*)(?:\.\d+)?$/;
    const values = cells.map((s, n) => {
      if (s === '') return null;
      if (s.length > 32 || !dec.test(s) || !Number.isFinite(Number(s)))
        fail('Metrics must be plain decimals or empty.');
      const x = Number(s);
      if ((n < 2 && (x < 0 || x > 1)) || (n === 2 && (x < 0 || x > Number.MAX_SAFE_INTEGER)) ||
          (n === 3 && x > 1)) fail('Metric outside its allowed range.');
      return x;
    });
    if (values.every(v => v === null)) fail('Provide at least one aggregate metric.');
    const key = JSON.stringify([model_label.toLowerCase(),start,end]);
    if (keys.has(key)) fail('Duplicate model and fiscal-year range.');
    keys.add(key);
    const [accuracy,macro_f1,mae_usd,r2] = values;
    return {model_label,fy_start:Number(start),fy_end:Number(end),n:Number(count),accuracy,macro_f1,mae_usd,r2};
  });
}

function initComparisonCsvPreview() {
  const picker=el('csvFile'), clear=el('csvClear'), status=el('csvStatus'), list=el('csvRows');
  let generation=0;
  picker.addEventListener('change',async()=>{
    const token=++generation;
    list.replaceChildren();
    const file=picker.files?.[0];
    picker.value='';  // let the same filename be selected again
    if (!file) { status.textContent='No preview loaded.'; return; }
    status.textContent='Checking aggregate CSV…';
    try {
      if (!Number.isInteger(file.size) || file.size > comparisonCsvMaxBytes) throw Error('Choose a UTF-8 CSV no larger than 64 KiB.');
      const bytes=await file.arrayBuffer();
      if (token!==generation) return;
      if (bytes.byteLength>comparisonCsvMaxBytes) throw Error('Choose a UTF-8 CSV no larger than 64 KiB.');
      let content;
      try { content=new TextDecoder('utf-8',{fatal:true}).decode(bytes); }
      catch { throw Error('File is not valid UTF-8.'); }
      const imported=parseComparisonCsv(content);
      const format=(key,value)=>value===null?'Not supplied':key==='mae_usd'
        ?new Intl.NumberFormat('en-US',{style:'currency',currency:'USD',maximumFractionDigits:2}).format(value)
        :display(key,value);
      for(const row of imported){
        const card=node('article',undefined,'card');
        card.append(node('h3',row.model_label));
        card.append(node('p','Reported fiscal years: '+row.fy_start+'–'+row.fy_end+' · Reported cohort size: '+row.n,'quiet'));
        for(const [key,label] of Object.entries({accuracy:'Accuracy',macro_f1:'Macro F1',mae_usd:'MAE (USD)',r2:'R²'}))
          card.append(node('p',label+': '+format(key,row[key])));
        list.append(card);
      }
      status.textContent='Previewed '+imported.length+' unverified aggregate '+(imported.length===1?'row':'rows')+'. No ranking.';
    } catch (err) {
      if (token!==generation) return;
      list.replaceChildren();
      status.textContent='Preview cleared. '+(err instanceof Error?err.message:'Could not read the file.');
    }
  });
  clear.addEventListener('click',()=>{
    generation++;
    picker.value='';
    list.replaceChildren();
    status.textContent='No preview loaded.';
  });
}
