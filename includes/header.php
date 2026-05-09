<?php
require_once __DIR__ . '/helpers.php';
require_once __DIR__ . '/lang.php';
$PAGE_TITLE = $PAGE_TITLE ?? 'BEL Kotdwar — Examination Portal';
$PUBLIC = $PUBLIC ?? false;
$ADMIN_SHELL = $ADMIN_SHELL ?? false;
?><!DOCTYPE html>
<html lang="<?= lang() ?>">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title><?= h($PAGE_TITLE) ?></title>
<script>
(function() {
  const serverNowMs = <?= (int) round(microtime(true) * 1000) ?>;
  const loadedAt = (typeof performance !== 'undefined' && typeof performance.now === 'function') ? performance.now() : 0;
  const timeZone = 'Asia/Kolkata';

  function nowMs() {
    const elapsed = (typeof performance !== 'undefined' && typeof performance.now === 'function') ? (performance.now() - loadedAt) : 0;
    return serverNowMs + elapsed;
  }

  function toDate(value) {
    if (value instanceof Date) return value;
    return new Date(value);
  }

  function formatDateTime(value, options) {
    const date = toDate(value);
    if (Number.isNaN(date.getTime())) return '—';
    return new Intl.DateTimeFormat('en-IN', Object.assign({
      timeZone,
      day: '2-digit',
      month: 'short',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit',
      hour12: true
    }, options || {})).format(date);
  }

  function formatInputDateTime(value) {
    const date = toDate(value);
    if (Number.isNaN(date.getTime())) return '';
    const parts = new Intl.DateTimeFormat('en-IN', {
      timeZone,
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit',
      hour12: false
    }).formatToParts(date);
    const map = {};
    for (const part of parts) {
      if (part.type !== 'literal') map[part.type] = part.value;
    }
    return `${map.year || '0000'}-${map.month || '01'}-${map.day || '01'}T${map.hour || '00'}:${map.minute || '00'}`;
  }

  function parseInputDateTime(value) {
    const match = /^([0-9]{4})-([0-9]{2})-([0-9]{2})T([0-9]{2}):([0-9]{2})$/.exec(String(value || ''));
    if (!match) return NaN;
    const year = Number(match[1]);
    const month = Number(match[2]) - 1;
    const day = Number(match[3]);
    const hour = Number(match[4]);
    const minute = Number(match[5]);
    return Date.UTC(year, month, day, hour, minute) - (5.5 * 60 * 60 * 1000);
  }

  window.__SERVER_TIME_BOOT = { serverNowMs, timeZone };
  window.getServerNowMs = nowMs;
  window.getServerNowDate = function() { return new Date(nowMs()); };
  window.formatServerDateTime = formatDateTime;
  window.formatServerTime = function(value) {
    return formatDateTime(value, { hour: '2-digit', minute: '2-digit', second: '2-digit' });
  };
  window.formatServerDate = function(value) {
    return formatDateTime(value, { hour: undefined, minute: undefined, second: undefined });
  };
  window.formatServerInputDateTime = formatInputDateTime;
  window.parseServerInputDateTime = parseInputDateTime;
})();
</script>
<!-- Bootstrap 5.3.2 - Local Offline Copy -->
<link rel="stylesheet" href="<?= url('assets/lib/bootstrap/css/bootstrap.min.css') ?>">
<!-- Font Awesome 6.5.1 - Local Offline Copy -->
<link rel="stylesheet" href="<?= url('assets/lib/fontawesome/css/all.min.css') ?>">
<!-- Custom Application Styles -->
<link rel="stylesheet" href="<?= url('assets/css/app.css') ?>">
</head>
<body class="<?= trim(($ADMIN_SHELL ? 'admin-body ' : '') . ($PUBLIC ? 'public-body' : '')) ?>">

<?php if ($PUBLIC): ?>
<div class="tricolor"><span></span><span></span><span></span></div>
<div class="gov-bar">
  <div class="container d-flex align-items-center justify-content-between">
    <div class="d-flex align-items-center gap-2">
      <span class="flag-swatch"></span>
      <span class="d-none d-sm-inline"><?= t('gov_in_hi') ?> · <?= t('gov_in') ?></span>
      <span class="muted">|</span>
      <span class="d-none d-md-inline"><?= t('mod') ?></span>
    </div>
    <div class="d-flex align-items-center gap-3">
      <span class="d-none d-md-inline muted">A- A A+</span>
      <a href="?lang=<?= lang() === 'en' ? 'hi' : 'en' ?>" class="lang-btn"><?= t('lang_toggle') ?></a>
    </div>
  </div>
</div>
<header class="brand-banner">
  <div class="container">
    <div class="brand-banner-inner">
      <a href="<?= url('index.php') ?>" class="brand-banner-mark" aria-label="<?= h(t('brand')) ?>">
        <img src="<?= url('assets/icons/BEL-Logo-Trnsprent.png') ?>" alt="BEL">
      </a>
      <div class="brand-banner-copy">
        <div class="brand-banner-title"><?= t('brand') ?></div>
        <div class="brand-banner-subtitle">GOVERNMENT OF INDIA, Ministry of Defence · Public Sector Undertaking, KOTDWAR</div>
        <div class="brand-banner-meta">Examination Portal · Kotdwar Unit</div>
      </div>
      <div class="brand-banner-badge">
        <span class="status-pill status-pill-compact"><span class="dot"></span> <?= t('system_online') ?></span>
      </div>
    </div>
  </div>
</header>
<div class="sub-bar">
  <div class="container d-flex align-items-center justify-content-between">
    <span><?= t('bar_portal') ?></span>
    <span class="muted d-none d-md-inline"><?= t('mod') ?></span>
  </div>
</div>
<?php endif; ?>


<?php foreach ((flash() ?: []) as $f):
  $type = $f['type'] === 'error' ? 'danger' : ($f['type'] === 'success' ? 'success' : ($f['type'] === 'warning' ? 'warning' : 'info'));
  $icons = [
    'success' => '<i class="fas fa-check-circle"></i>',
    'danger' => '<i class="fas fa-exclamation-circle"></i>',
    'warning' => '<i class="fas fa-exclamation-triangle"></i>',
    'info' => '<i class="fas fa-info-circle"></i>',
  ];
?>
  <div class="container mt-3">
    <div class="flash-message alert-<?= $type ?> fade show mb-0" data-auto-dismiss="5000" role="alert">
      <div class="icon"><?= $icons[$type] ?? $icons['info'] ?></div>
      <div class="content"><?= h($f['msg']) ?></div>
      <button type="button" class="close-btn" aria-label="Close"><i class="fas fa-times"></i></button>
    </div>
  </div>
<?php endforeach; ?>
