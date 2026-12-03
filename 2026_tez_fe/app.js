require('dotenv').config();
const express = require('express');
const { engine } = require('express-handlebars');
const path = require('path');

const app = express();

app.engine('hbs', engine({
  extname: '.hbs',
  defaultLayout: 'main',
  layoutsDir: path.join(__dirname, 'views/layouts'),
  partialsDir: path.join(__dirname, 'views/partials'),
  helpers: {
    inc:         (i)     => i + 1,
    trNum:       (v)     => v == null ? '–' : String(v).replace('.', ','),
    trSigned:    (v)     => v == null ? '–' : ((v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v).toFixed(1)).replace('.', ','),
    scoreClass:  (ok, n) => ok === n ? 'text-bg-success' : ok === 0 ? 'text-bg-danger' : 'text-bg-warning',
    json:        (v)     => JSON.stringify(v).replace(/</g, '\\u003c'),
    // Modellerin sabit renk sırası (renk modele bağlı, sıralamaya değil)
    modelSlot:   (k)     => ({ 'claude-opus-4.5': 1, 'gemini-2.5-pro': 2, 'gpt-5.2': 3, grok: 4, 'deepseek-r1': 5, 'llama-4-scout': 6 }[k] || 1),
    // Isı haritası: tek renk tonu (mavi), açıktan koyuya; 50% → en açık, 95% → en koyu
    heatStyle:   (v)     => {
      if (v == null) return '';
      const t = Math.max(0, Math.min(1, (v - 50) / 45));
      const mix = (a, b) => Math.round(a + (b - a) * t);
      const [r, g, b] = [mix(234, 21), mix(243, 80), mix(253, 160)];
      return `background:rgb(${r},${g},${b});color:${t > 0.55 ? '#fff' : '#191919'};`;
    },
    signed:      (v)     => v == null ? '–' : (v > 0 ? '+' : '') + v.toFixed(1),
    deltaClass:  (v)     => v == null ? '' : v <= -3 ? 'text-danger fw-bold' : v < 0 ? 'text-danger' : 'text-success',
    datasetKeyOf: (short) => ({ 'BIG-bench': 'bigbench_abstract_narrative', ARN: 'arn', MORABLES: 'morables', AnaloBench: 'analobench' }[short] || 'all'),
    eq:          (a, b)  => a === b,
    truncate:    (str, len) => str && str.length > len ? str.slice(0, len) + '…' : (str || ''),
    formatDate:  (d)     => d ? new Date(d).toLocaleString('tr-TR') : '-',
    promptColor: (pt)    => ({ original: 'secondary', ner: 'info', nerw2v: 'primary' }[pt] || 'secondary'),
    modelShort:  (m)     => m ? (m.split('/')[1] || m) : m,
    // ARN: question_id = 100000 + ARN id, MORABLES: 200000 + kayıt sırası
    questionLabel: (id, ds) =>
      ds === 'arn'      ? `ARN-${String(id - 100000).padStart(4, '0')}` :
      ds === 'morables' ? `MOR-${String(id - 200000).padStart(4, '0')}` :
      ds === 'analobench' ? `ANB-${String(id - 300000).padStart(4, '0')}` : `Q${id}`,
    datasetShort:  (ds)     => ({ bigbench_abstract_narrative: 'BIG-bench', arn: 'ARN', morables: 'MORABLES', analobench: 'AnaloBench' }[ds] || ds),
    datasetColor:  (ds)     => ({ bigbench_abstract_narrative: 'secondary', arn: 'warning', morables: 'success', analobench: 'info' }[ds] || 'dark'),
    // MORABLES seçenek türleri (çeldirici sınıfları)
    choiceClass:   (c)      => ({
      ground_truth:        'doğru ders',
      similar_characters:  'benzer karakterler',
      based_on_adjectives: 'sıfat tabanlı',
      injected_adjectives: 'sıfat eklenmiş',
      partial_story:       'kısmi hikâye',
    }[c] || c),
    // run_tag → kısa sürüm etiketi (arn_v2_choices_2026-12-02 → v2)
    // Experiment Lab: ıraksak (diverging) ısı rengi — negatif turuncu, 0 gri, pozitif mavi; değer hücrede yazılı
    divStyle:      (v, span) => {
      if (v == null) return 'background:#f8f9fa;color:#6c757d;';
      const t = Math.max(-1, Math.min(1, v / (span || 20)));
      const mix = (a, b, k) => Math.round(a + (b - a) * k);
      const [r, g, b] = t >= 0 ? [mix(241, 37, t), mix(243, 125, t), mix(245, 224, t)]
                               : [mix(241, 244, -t), mix(243, 114, -t), mix(245, 48, -t)];
      return `background:rgb(${r},${g},${b});color:${Math.abs(t) > 0.6 ? '#fff' : '#191919'};`;
    },
    money:         (v)      => v == null ? '–' : '$' + Number(v).toFixed(4),
    statusColor:   (s)      => ({ planned: 'secondary', running: 'primary', paused: 'warning', completed: 'success',
                                  stopped_budget: 'danger', failed: 'danger', 'tamam': 'success', 'sürüyor': 'primary',
                                  'planlandı': 'info', bekliyor: 'light' }[s] || 'secondary'),
    includes:      (arr, v) => Array.isArray(arr) && arr.includes(v),
    join:          (arr, sep) => Array.isArray(arr) ? arr.join(typeof sep === 'string' ? sep : ', ') : '',
    runShort:      (tag)    => { const m = /(?:^|_)(v\d+)/.exec(tag || ''); return m ? m[1] : (tag || '-'); },
  },
}));

app.set('view engine', 'hbs');
app.set('views', path.join(__dirname, 'views'));
app.use(express.urlencoded({ extended: false }));

app.use('/',          require('./routes/dashboard'));
app.use('/responses', require('./routes/responses'));
app.use('/lab',       require('./routes/lab'));

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`Panel: http://localhost:${PORT}`));
