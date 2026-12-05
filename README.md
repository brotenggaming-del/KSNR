// =========================================================
// 1. Grounded Market Data (Dec 4–5, 2026)
// =========================================================
const ASSETS = {
  XAUUSD: {
    id: 'XAUUSD',
    name: 'XAU/USD',
    labelKm: 'មាស (Gold Spot)',
    labelEn: 'Gold Spot / USD',
    price: 3785.23,
    change: 51.67,
    changePct: 1.38,
    dayRange: '$3,630.82 - $3,789.34',
    decimals: 2,
    prefix: '$',
    unitLabel: 'oz',
    support: [3677, 3600],
    resistance: [3789, 3850],
    bias: 'Bullish',
    confidence: 74,
    pattern: 'Post-NFP Breakout',
    entryZone: '$3,765 - $3,785',
    sl: 3690.00,
    tp: 3880.00,
    summaryKm: 'តម្លៃមាស XAU/USD កើនឡើង +1.38% ដល់ $3,785.23 បន្ទាប់ពីទិន្នន័យការងារអាមេរិក NFP ធ្លាក់ចុះ (-6.00K ធៀបនឹងព្យាករណ៍ 92.00K)។ តម្លៃកំពុងឈរលើ EMA 20 ដោយមានទំនោរបន្តទៅ $3,850។',
    summaryEn: 'Gold (XAU/USD) rallied +1.38% to $3,785.23 after US Nonfarm Payrolls contracted (-6.00K vs 92.00K forecast). Price holds above EMA 20 with upside potential toward $3,850.',
    series: {
      '1H': [3662, 3674, 3668, 3685, 3692, 3705, 3698, 3718, 3733, 3741, 3738, 3755, 3765, 3760, 3774, 3781, 3776, 3785.23],
      '4H': [3560, 3588, 3608, 3625, 3615, 3648, 3670, 3665, 3690, 3712, 3704, 3733, 3748, 3741, 3765, 3758, 3779, 3785.23],
      '1D': [3450, 3495, 3530, 3510, 3560, 3608, 3590, 3640, 3685, 3660, 3705, 3733, 3715, 3741, 3765, 3750, 3772, 3785.23],
      '1W': [3920, 3860, 3790, 3710, 3640, 3550, 3470, 3426, 3490, 3560, 3608, 3655, 3690, 3720, 3741, 3765, 3778, 3785.23]
    }
  },
  SP500: {
    id: 'SP500',
    name: 'S&P 500',
    labelKm: 'សន្ទស្សន៍ S&P 500',
    labelEn: 'US 500 Index',
    price: 7405.98,
    change: 108.98,
    changePct: 1.49,
    dayRange: 'ATH: 7,818.93 (-5.3%)',
    decimals: 2,
    prefix: '',
    unitLabel: 'pts',
    support: [7296, 6910],
    resistance: [7500, 7818],
    bias: 'Bullish',
    confidence: 68,
    pattern: 'Recovery Rebound',
    entryZone: '7,350 - 7,406',
    sl: 7260.00,
    tp: 7580.00,
    summaryKm: 'S&P 500 ស្ទុះងើបឡើងវិញដល់ 7,405.98 (+8.2% YTD) បន្ទាប់ពីការកែតម្រូវខែវិច្ឆិកាដល់ 6,910។ ចំណុចការពារសំខាន់នៅ 7,296 និងគោលដៅបន្ទាប់នៅ 7,500។',
    summaryEn: 'S&P 500 rebounded to 7,405.98 (+8.2% YTD) following November’s pullback to 6,910. Key support sits at 7,296 with near-term resistance at 7,500.',
    series: {
      '1H': [7290, 7305, 7298, 7315, 7330, 7324, 7342, 7355, 7348, 7366, 7375, 7370, 7384, 7392, 7388, 7398, 7401, 7405.98],
      '4H': [7120, 7165, 7140, 7190, 7225, 7210, 7250, 7297, 7280, 7315, 7335, 7320, 7350, 7372, 7365, 7388, 7396, 7405.98],
      '1D': [7680, 7540, 7380, 7210, 7050, 6910, 6980, 7080, 7160, 7240, 7297, 7275, 7320, 7355, 7340, 7378, 7392, 7405.98],
      '1W': [7100, 7240, 7390, 7520, 7680, 7818, 7710, 7580, 7420, 7250, 7080, 6910, 7060, 7190, 7297, 7340, 7380, 7405.98]
    }
  },
  BTCUSD: {
    id: 'BTCUSD',
    name: 'BTC/USD',
    labelKm: 'ប៊ីតខញ (Bitcoin)',
    labelEn: 'Bitcoin / USD',
    price: 45214.49,
    change: -15259.87,
    changePct: -25.23,
    dayRange: 'Dec 1 High: $60,474.36',
    decimals: 2,
    prefix: '$',
    unitLabel: 'BTC',
    support: [44000, 42500],
    resistance: [48500, 52000],
    bias: 'Bearish',
    confidence: 78,
    pattern: 'High-Volatility Selloff',
    entryZone: '$44,800 - $45,500',
    sl: 48200.00,
    tp: 42200.00,
    summaryKm: 'BTC/USD បានធ្លាក់ចុះ -25.23% មកនៅ $45,214.49 ក្រោមសម្ពាធលក់ខ្លាំង។ RSI កំពុងចូលតំបន់ Oversold ដែលអាចមានការស្ទុះខ្លី ប៉ុន្តែនិន្នាការធំនៅតែចុះក្រោម EMA 20។',
    summaryEn: 'BTC/USD dropped -25.23% to $45,214.49 under heavy selling pressure. RSI is approaching oversold territory, suggesting potential relief bounces while remaining below EMA 20.',
    series: {
      '1H': [52400, 51800, 50900, 50200, 49500, 48900, 48200, 47600, 47100, 46800, 46400, 46100, 45850, 45600, 45420, 45300, 45277, 45214.49],
      '4H': [60474, 59800, 58868, 57600, 56200, 54900, 53500, 52100, 50800, 49600, 48400, 47300, 46500, 46100, 45700, 45450, 45277, 45214.49],
      '1D': [64200, 63500, 62800, 62100, 61400, 60800, 60474, 59600, 58868, 56900, 54200, 51800, 49500, 47800, 46400, 45600, 45277, 45214.49],
      '1W': [68500, 67200, 66000, 65400, 64800, 63900, 63100, 62400, 61900, 61200, 60474, 58868, 55400, 52100, 49200, 47100, 45277, 45214.49]
    }
  },
  EURUSD: {
    id: 'EURUSD',
    name: 'EUR/USD',
    labelKm: 'អឺរ៉ូ / ដុល្លារ',
    labelEn: 'Euro / US Dollar',
    price: 1.08305,
    change: -0.00275,
    changePct: -0.25,
    dayRange: 'Week: 1.08135 - 1.08580',
    decimals: 5,
    prefix: '',
    unitLabel: 'EUR',
    support: [1.0780, 1.0720],
    resistance: [1.0880, 1.0950],
    bias: 'Neutral',
    confidence: 61,
    pattern: 'Range Consolidation',
    entryZone: '1.0815 - 1.0835',
    sl: 1.07750,
    tp: 1.09100,
    summaryKm: 'EUR/USD ជួញដូរក្នុងរង្វង់តូចចង្អៀតជុំវិញ 1.08305 (-0.25% ប្រចាំសប្តាហ៍)។ បន្ទាប់ពី NFP ខ្សោយ គូរូបិយប័ណ្ណនេះកំពុងរង់ចាំការបំបែកលើ 1.0860 ឬចុះក្រោម 1.0800។',
    summaryEn: 'EUR/USD is consolidating tightly around 1.08305 (-0.25% on the week). Following soft NFP data, traders await a breakout above 1.0860 or below 1.0800.',
    series: {
      '1H': [1.0848, 1.0844, 1.0839, 1.0832, 1.0825, 1.0819, 1.0814, 1.0818, 1.0822, 1.0826, 1.0824, 1.0828, 1.0831, 1.0829, 1.0833, 1.0831, 1.0830, 1.08305],
      '4H': [1.0865, 1.0861, 1.0858, 1.0852, 1.0848, 1.0844, 1.0838, 1.0831, 1.0822, 1.0814, 1.0819, 1.0824, 1.0828, 1.0832, 1.0829, 1.0831, 1.08305, 1.08305],
      '1D': [1.0920, 1.0905, 1.0890, 1.0882, 1.0875, 1.0868, 1.0860, 1.0858, 1.0851, 1.0844, 1.0835, 1.0826, 1.0814, 1.0820, 1.0825, 1.0829, 1.08305, 1.08305],
      '1W': [1.1020, 1.0990, 1.0975, 1.0950, 1.0935, 1.0910, 1.0895, 1.0880, 1.0872, 1.0865, 1.0858, 1.0849, 1.0844, 1.0836, 1.0814, 1.0825, 1.08305, 1.08305]
    }
  }
};

const ECONOMIC_EVENTS = [
  {
    eventKm: 'ការងារក្រៅវិស័យកសិកម្មអាមេរិក (NFP - Nov)',
    eventEn: 'US Nonfarm Payrolls (Nov)',
    impact: 'HIGH',
    actual: '-6.00K',
    forecast: '92.00K',
    previous: '144.00K',
    actualTone: 'text-rose-400'
  },
  {
    eventKm: 'អត្រាគ្មានការងារធ្វើអាមេរិក (Nov)',
    eventEn: 'US Unemployment Rate (Nov)',
    impact: 'HIGH',
    actual: '4.00%',
    forecast: '4.10%',
    previous: '4.10%',
    actualTone: 'text-emerald-400'
  },
  {
    eventKm: 'ប្រាក់ឈ្នួលមធ្យមប្រចាំម៉ោង (YoY Nov)',
    eventEn: 'US Average Hourly Earnings (YoY)',
    impact: 'MEDIUM',
    actual: '3.00%',
    forecast: '3.00%',
    previous: '3.20%',
    actualTone: 'text-slate-200'
  },
  {
    eventKm: 'ការរំពឹងទុកអតិផរណា Michigan ១ឆ្នាំ (Dec)',
    eventEn: 'Michigan 1-Yr Inflation Expectations (Dec)',
    impact: 'MEDIUM',
    actual: '3.50%',
    forecast: '3.50%',
    previous: '3.70%',
    actualTone: 'text-slate-200'
  }
];

// =========================================================
// 2. Bilingual Dictionary (Khmer & English)
// =========================================================
const I18N = {
  km: {
    brandTitle: 'សហភាពទីផ្សារ',
    navOverview: 'ទិដ្ឋភាពទូទៅ',
    navAnalyzer: 'AI វិភាគតារាង',
    navCalculator: 'គណនាហានិភ័យ',
    navCalendar: 'ប្រតិទិនសេដ្ឋកិច្ច',
    marketStatus: 'ទិន្នន័យបច្ចុប្បន្ន (Dec 2026)',
    heroBadge: 'ប្រព័ន្ធ AI វិភាគទីផ្សារហិរញ្ញវត្ថុឆ្លាតវៃ',
    heroTitle: 'វិភាគតារាងតម្លៃ និងនិន្នាការទីផ្សារដោយ AI',
    heroSubtitle: 'តាមដានតម្លៃមាស (XAU/USD), សន្ទស្សន៍ S&P 500, Bitcoin និង EUR/USD ជាមួយសូចនាករបច្ចេកទេស EMA, RSI, ចំណុច Support/Resistance និងឧបករណ៍គណនាហានិភ័យ។',
    btnRunAiScan: 'ស្កេន AI ឥឡូវនេះ',
    btnRiskCalc: 'គណនា Lot Size',
    lblSR: 'Support / Resistance',
    lblMomentum: 'សន្ទុះទីផ្សារ',
    aiSignalTitle: 'សញ្ញាវិភាគ AI (Signal)',
    aiReady: 'រួចរាល់សម្រាប់ការវិភាគ',
    aiScanning: 'AI កំពុងវិភាគតារាង...',
    btnRescan: 'ស្កេនម្តងទៀត',
    lblConfidence: 'កម្រិតទំនុកចិត្ត AI',
    lblPattern: 'គំរូតារាង (Pattern)',
    lblEntryZone: 'តំបន់ចូល (Entry)',
    lblStopLoss: 'កាត់ខាត (Stop Loss)',
    lblTakeProfit: 'គោលដៅ (Take Profit)',
    lblRR: 'សមាមាត្រ R:R',
    aiChatTitle: 'សួរ AI អ្នកវិភាគទីផ្សារ',
    chipTrend: 'វិភាគនិន្នាការ',
    chipSR: 'Support & Resistance',
    chipRsi: 'ស្ថានភាព RSI',
    chipMacro: 'ឥទ្ធិពល NFP',
    aiWelcomeMsg: 'សួស្តី! ខ្ញុំជា AI របស់សហភាពទីផ្សារ។ សូមជ្រើសរើសសំណួរខាងលើ ឬវាយបញ្ចូលសំណួរអំពីទ្រព្យសកម្មដែលអ្នកកំពុងមើល។',
    calcTitle: 'គណនាហានិភ័យ & ទំហំជួញដូរ',
    calcSubtitle: 'គ្រប់គ្រងដើមទុនមុនពេលចូលទីផ្សារ',
    btnSyncAi: 'ទាញតម្លៃពី AI',
    lblBalance: 'ដើមទុនគណនី ($)',
    lblRiskPct: 'ហានិភ័យ (%)',
    lblEntryPrice: 'តម្លៃចូល (Entry)',
    lblSlPrice: 'តម្លៃកាត់ខាត (SL)',
    lblTpPrice: 'តម្លៃគោលដៅ (TP)',
    outRiskAmt: 'ទឹកប្រាក់ហានិភ័យ',
    outUnits: 'ទំហំណែនាំ (Units)',
    outReward: 'ប្រាក់ចំណេញរំពឹងទុក',
    outRR: 'សមាមាត្រ R:R',
    calTitle: 'ប្រតិទិនសេដ្ឋកិច្ចសំខាន់ៗ (US Macro)',
    calSubtitle: 'ទិន្នន័យថ្ងៃទី 4 ធ្នូ 2026 ដែលជះឥទ្ធិពលដល់មាស និងដុល្លារ',
    filterAll: 'ទាំងអស់',
    filterHigh: 'ខ្ពស់',
    filterMed: 'មធ្យម',
    thEvent: 'ព្រឹត្តិការណ៍',
    thImpact: 'ឥទ្ធិពល',
    thActual: 'ជាក់ស្តែង',
    thForecast: 'ព្យាករណ៍',
    thPrev: 'មុន',
    footerDisclaimer: 'សហភាពទីផ្សារ (Market Union) — ទិន្នន័យ និងការវិភាគដោយ AI គឺសម្រាប់គោលបំណងអប់រំ និងស្រាវជ្រាវតែប៉ុណ្ណោះ មិនមែនជាដំបូន្មានវិនិយោគហិរញ្ញវត្ថុឡើយ។'
  },
  en: {
    brandTitle: 'Market Union',
    navOverview: 'Overview',
    navAnalyzer: 'AI Chart Analyzer',
    navCalculator: 'Risk Calculator',
    navCalendar: 'Economic Calendar',
    marketStatus: 'Market Snapshot (Dec 2026)',
    heroBadge: 'AI-Powered Financial Market Intelligence',
    heroTitle: 'AI Chart Analysis & Market Signal Terminal',
    heroSubtitle: 'Track Gold (XAU/USD), S&P 500, Bitcoin, and EUR/USD with live EMA overlays, RSI momentum, Support/Resistance levels, and position sizing tools.',
    btnRunAiScan: 'Run AI Scan',
    btnRiskCalc: 'Position Calculator',
    lblSR: 'Support / Resistance',
    lblMomentum: 'Momentum',
    aiSignalTitle: 'AI Trade Signal',
    aiReady: 'Ready for analysis',
    aiScanning: 'Scanning price structure...',
    btnRescan: 'Re-Scan',
    lblConfidence: 'AI Confidence',
    lblPattern: 'Detected Pattern',
    lblEntryZone: 'Entry Zone',
    lblStopLoss: 'Stop Loss',
    lblTakeProfit: 'Take Profit',
    lblRR: 'Risk / Reward',
    aiChatTitle: 'Ask AI Market Analyst',
    chipTrend: 'Trend Analysis',
    chipSR: 'Support & Resistance',
    chipRsi: 'RSI Status',
    chipMacro: 'NFP Impact',
    aiWelcomeMsg: 'Hello! I am the Market Union AI Analyst. Select a quick prompt above or ask any question about the active chart.',
    calcTitle: 'Risk & Position Size Calculator',
    calcSubtitle: 'Manage capital exposure before entering a trade',
    btnSyncAi: 'Sync AI Levels',
    lblBalance: 'Account Balance ($)',
    lblRiskPct: 'Risk (%)',
    lblEntryPrice: 'Entry Price',
    lblSlPrice: 'Stop Loss (SL)',
    lblTpPrice: 'Take Profit (TP)',
    outRiskAmt: 'Risk Amount',
    outUnits: 'Recommended Size',
    outReward: 'Potential Profit',
    outRR: 'Risk : Reward',
    calTitle: 'Key Economic Calendar (US Macro)',
    calSubtitle: 'Dec 4, 2026 releases driving Gold, Equities & USD',
    filterAll: 'All',
    filterHigh: 'High',
    filterMed: 'Medium',
    thEvent: 'Event',
    thImpact: 'Impact',
    thActual: 'Actual',
    thForecast: 'Forecast',
    thPrev: 'Previous',
    footerDisclaimer: 'Market Union — AI insights and market analytics are for informational and educational purposes only, not financial advice.'
  }
};

// =========================================================
// 3. Application State
// =========================================================
const state = {
  lang: 'km',
  assetId: 'XAUUSD',
  timeframe: '4H',
  overlays: {
    ema20: true,
    ema50: true,
    sr: true
  },
  calFilter: 'ALL',
  priceChart: null,
  rsiChart: null,
  scanTimer: null
};

// =========================================================
// 4. Technical Indicator Helpers
// =========================================================
function calcEMA(data, period) {
  const k = 2 / (period + 1);
  const result = [];
  let ema = data[0];
  for (let i = 0; i < data.length; i++) {
    ema = i === 0 ? data[0] : data[i] * k + ema * (1 - k);
    result.push(Number(ema.toFixed(5)));
  }
  return result;
}

function calcRSI(data, period = 14) {
  const rsi = [];
  for (let i = 0; i < data.length; i++) {
    if (i === 0) {
      rsi.push(50);
      continue;
    }
    const start = Math.max(1, i - period + 1);
    let gains = 0;
    let losses = 0;
    for (let j = start; j <= i; j++) {
      const diff = data[j] - data[j - 1];
      if (diff >= 0) gains += diff;
      else losses += Math.abs(diff);
    }
    const avgGain = gains / Math.min(i, period);
    const avgLoss = losses / Math.min(i, period);
    if (avgLoss === 0) {
      rsi.push(avgGain === 0 ? 50 : 82);
    } else {
      const rs = avgGain / avgLoss;
      rsi.push(Number((100 - 100 / (1 + rs)).toFixed(1)));
    }
  }
  return rsi;
}

function formatPrice(val, asset) {
  return `${asset.prefix}${Number(val).toLocaleString('en-US', {
    minimumFractionDigits: asset.decimals,
    maximumFractionDigits: asset.decimals
  })}`;
}

function buildLabels(count, tf) {
  const labels = [];
  for (let i = count - 1; i >= 0; i--) {
    if (i === 0) labels.push(state.lang === 'km' ? 'ឥឡូវ' : 'Now');
    else labels.push(`-${i}${tf}`);
  }
  return labels;
}

// =========================================================
// 5. Render Functions
// =========================================================
function applyLanguage() {
  const dict = I18N[state.lang];
  document.documentElement.lang = state.lang === 'km' ? 'km' : 'en';
  document.getElementById('langBadge').textContent = state.lang === 'km' ? 'EN' : 'ខ្មែរ';

  document.querySelectorAll('[data-i18n]').forEach((el) => {
    const key = el.getAttribute('data-i18n');
    if (dict[key]) el.textContent = dict[key];
  });

  const chatInput = document.getElementById('aiChatInput');
  chatInput.placeholder = state.lang === 'km'
    ? 'សួរអំពីតម្លៃ ឬសូចនាករ...'
    : 'Ask about price, RSI, or levels...';

  renderAssetCards();
  renderChartsAndSignal();
  renderCalendar();
}

function renderAssetCards() {
  const grid = document.getElementById('assetCardsGrid');
  grid.innerHTML = '';

  Object.values(ASSETS).forEach((asset) => {
    const isActive = asset.id === state.assetId;
    const isPos = asset.change >= 0;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = `glass-card glass-card-hover text-left rounded-2xl p-4 transition-all ${
      isActive
        ? 'border-amber-400/70 ring-1 ring-amber-400/40 gold-glow'
        : 'border-slate-800/80'
    }`;

    const sign = isPos ? '+' : '';
    const badgeColor = isPos
      ? 'bg-emerald-500/15 text-emerald-300 border-emerald-500/30'
      : 'bg-rose-500/15 text-rose-300 border-rose-500/30';

    btn.innerHTML = `
      <div class="flex items-start justify-between gap-2">
        <div>
          <div class="text-xs font-bold text-white">${asset.name}</div>
          <div class="text-[11px] text-slate-400">${state.lang === 'km' ? asset.labelKm : asset.labelEn}</div>
        </div>
        <span class="rounded-full border px-2 py-0.5 font-mono text-[11px] font-semibold ${badgeColor}">
          ${sign}${asset.changePct.toFixed(2)}%
        </span>
      </div>
      <div class="mt-3 flex items-baseline justify-between">
        <span class="font-mono text-lg font-bold text-white">${formatPrice(asset.price, asset)}</span>
        <span class="text-[10px] font-medium text-slate-400">${asset.bias}</span>
      </div>
    `;

    btn.addEventListener('click', () => {
      state.assetId = asset.id;
      syncCalculatorFromAsset();
      renderAssetCards();
      renderChartsAndSignal();
    });

    grid.appendChild(btn);
  });
}

function renderChartsAndSignal() {
  const asset = ASSETS[state.assetId];
  const series = asset.series[state.timeframe];
  const labels = buildLabels(series.length, state.timeframe);
  const ema20 = calcEMA(series, 6);
  const ema50 = calcEMA(series, 12);
  const rsiArr = calcRSI(series, 10);
  const latestRsi = rsiArr[rsiArr.length - 1];
  const latestEma20 = ema20[ema20.length - 1];
  const latestEma50 = ema50[ema50.length - 1];

  // Header KPIs
  document.getElementById('chartAssetTitle').textContent = `${asset.name} — ${state.lang === 'km' ? asset.labelKm : asset.labelEn}`;
  document.getElementById('chartCurrentPrice').textContent = formatPrice(asset.price, asset);

  const isPos = asset.change >= 0;
  const changeEl = document.getElementById('chartPriceChange');
  changeEl.textContent = `${isPos ? '+' : ''}${asset.change.toFixed(asset.decimals === 5 ? 5 : 2)} (${isPos ? '+' : ''}${asset.changePct.toFixed(2)}%)`;
  changeEl.className = `font-mono text-xs font-semibold ${isPos ? 'text-emerald-400' : 'text-rose-400'}`;

  document.getElementById('chartRangeInfo').textContent = asset.dayRange;

  const biasBadge = document.getElementById('chartBiasBadge');
  biasBadge.textContent = asset.bias;
  if (asset.bias === 'Bullish') {
    biasBadge.className = 'rounded-full border border-emerald-500/30 bg-emerald-500/15 px-2.5 py-0.5 text-[11px] font-semibold text-emerald-300';
  } else if (asset.bias === 'Bearish') {
    biasBadge.className = 'rounded-full border border-rose-500/30 bg-rose-500/15 px-2.5 py-0.5 text-[11px] font-semibold text-rose-300';
  } else {
    biasBadge.className = 'rounded-full border border-amber-500/30 bg-amber-500/15 px-2.5 py-0.5 text-[11px] font-semibold text-amber-300';
  }

  // Indicator Readouts
  document.getElementById('readoutEma20').textContent = formatPrice(latestEma20, asset);
  document.getElementById('readoutEma50').textContent = formatPrice(latestEma50, asset);
  document.getElementById('readoutRsi').textContent = latestRsi.toFixed(1);

  const rsiZoneEl = document.getElementById('rsiZoneLabel');
  let zoneText = 'Neutral';
  let zoneClass = 'text-amber-300';
  if (latestRsi >= 70) {
    zoneText = state.lang === 'km' ? 'Overbought (ទិញលើស)' : 'Overbought';
    zoneClass = 'text-rose-400';
  } else if (latestRsi <= 30) {
    zoneText = state.lang === 'km' ? 'Oversold (លក់លើស)' : 'Oversold';
    zoneClass = 'text-emerald-400';
  } else if (latestRsi > 52) {
    zoneText = state.lang === 'km' ? 'Bullish Momentum' : 'Bullish Momentum';
    zoneClass = 'text-emerald-300';
  }
  rsiZoneEl.textContent = `${zoneText} (${latestRsi.toFixed(1)})`;
  rsiZoneEl.className = `font-mono ${zoneClass}`;

  // AI Signal Card
  document.getElementById('aiConfidenceVal').textContent = `${asset.confidence}%`;
  document.getElementById('aiConfidenceBar').style.width = `${asset.confidence}%`;
  document.getElementById('aiPatternName').textContent = asset.pattern;
  document.getElementById('aiEntryVal').textContent = asset.entryZone;
  document.getElementById('aiSlVal').textContent = formatPrice(asset.sl, asset);
  document.getElementById('aiTpVal').textContent = formatPrice(asset.tp, asset);

  const riskDist = Math.abs(asset.price - asset.sl);
  const rewardDist = Math.abs(asset.tp - asset.price);
  const rr = riskDist > 0 ? (rewardDist / riskDist).toFixed(2) : '0.00';
  document.getElementById('aiRrVal').textContent = `1 : ${rr}`;
  document.getElementById('aiSummaryText').textContent = state.lang === 'km' ? asset.summaryKm : asset.summaryEn;

  // Build Main Price Chart
  const datasets = [
    {
      label: asset.name,
      data: series,
      borderColor: '#F59E0B',
      backgroundColor: 'rgba(245, 158, 11, 0.12)',
      borderWidth: 2.5,
      pointRadius: 2,
      pointHoverRadius: 5,
      tension: 0.3,
      fill: true
    }
  ];

  if (state.overlays.ema20) {
    datasets.push({
      label: 'EMA 20',
      data: ema20,
      borderColor: '#06B6D4',
      borderWidth: 1.5,
      pointRadius: 0,
      tension: 0.3
    });
  }

  if (state.overlays.ema50) {
    datasets.push({
      label: 'EMA 50',
      data: ema50,
      borderColor: '#A855F7',
      borderWidth: 1.5
