/**
 * Hristiyana Creative — order receiver (Google Apps Script web app).
 *
 * The website sends each order in three kinds of requests:
 *   start  -> creates a folder in Google Drive with order.txt, returns orderId
 *   files  -> saves a batch of photos into that folder
 *   finish -> emails you the order details and a link to the folder
 *
 * Setup: see docs/ORDERS_SETUP.md in the website folder.
 */

var NOTIFY_EMAIL = Session.getEffectiveUser().getEmail(); // the account that deploys the script
var ROOT_FOLDER_NAME = 'Hristiyana Creative – поръчки';
var MAX_FILES = 400;
var MAX_FILE_BYTES = 15 * 1024 * 1024;

var LABELS = {
  type: 'Вид', format: 'Формат', frame: 'Рамка', price: 'Цена (€)', count: 'Брой снимки', photo_count: 'Качени снимки',
  people: 'Брой хора', car_name: 'Име на постера', car_model: 'Марка и модел', car_year: 'Година', car_engine: 'Двигател',
  car_power: 'Мощност', car_torque: 'Въртящ момент', car_zero: '0–100', car_top: 'Макс. скорост', car_weight: 'Тегло',
  love_names: 'Имена', love_date: 'Дата', poster_text: 'Текст на постера', wishes: 'Идея / стил',
  name: 'Име', phone: 'Телефон (Viber)', email: 'Имейл', city: 'Град', econt: 'Еконт офис / адрес', notes: 'Бележки', lang: 'Език'
};

function doGet() {
  return json({ ok: true, service: 'hristiyana-orders' });
}

function doPost(e) {
  try {
    var body = JSON.parse(e.postData.contents);
    if (body.action === 'start') return json(start(body));
    if (body.action === 'files') return json(saveFiles(body));
    if (body.action === 'finish') return json(finish(body));
    return json({ ok: false, error: 'Unknown action' });
  } catch (err) {
    return json({ ok: false, error: String(err && err.message || err) });
  }
}

function start(body) {
  var fields = clean(body.fields || {});
  if (!fields.name || !fields.phone) throw new Error('Missing name or phone');
  var form = body.form === 'photo-order' ? 'Снимки 10×15' : 'Постер';
  var stamp = Utilities.formatDate(new Date(), 'Europe/Sofia', 'yyyy-MM-dd HH-mm');
  var id = Utilities.getUuid().slice(0, 8);
  var folder = rootFolder().createFolder(stamp + ' · ' + form + ' · ' + fields.name.slice(0, 40) + ' · ' + id);
  folder.createFile('order.txt', describe(form, fields), MimeType.PLAIN_TEXT);
  PropertiesService.getScriptProperties().setProperty('order_' + id, JSON.stringify({ folderId: folder.getId(), form: form, files: 0, expected: Number(body.fileCount) || 0 }));
  return { ok: true, orderId: id };
}

function saveFiles(body) {
  var meta = loadMeta(body.orderId);
  var folder = DriveApp.getFolderById(meta.folderId);
  var list = body.files || [];
  list.forEach(function (f) {
    if (meta.files >= MAX_FILES) throw new Error('Too many files');
    var bytes = Utilities.base64Decode(String(f.data || ''));
    if (bytes.length > MAX_FILE_BYTES) throw new Error('File too large');
    var name = String(f.name || 'photo.jpg').replace(/[^\w.\-а-яА-Я ]/g, '_').slice(0, 80);
    meta.files++;
    folder.createFile(Utilities.newBlob(bytes, 'image/jpeg', ('000' + meta.files).slice(-3) + '_' + name));
  });
  PropertiesService.getScriptProperties().setProperty('order_' + body.orderId, JSON.stringify(meta));
  return { ok: true, saved: meta.files };
}

function finish(body) {
  var meta = loadMeta(body.orderId);
  var folder = DriveApp.getFolderById(meta.folderId);
  var text = folder.getFilesByName('order.txt').next().getBlob().getDataAsString();
  var subject = 'Нова поръчка · ' + meta.form + ' · ' + folder.getName().split(' · ')[2];
  var html = '<p><b>' + esc(meta.form) + '</b> · снимки: ' + meta.files + '</p>' +
    '<pre style="font:14px/1.5 sans-serif;white-space:pre-wrap">' + esc(text) + '</pre>' +
    '<p><a href="' + folder.getUrl() + '">Отвори папката със снимките</a></p>';
  MailApp.sendEmail({ to: NOTIFY_EMAIL, subject: subject, htmlBody: html, body: text + '\n\n' + folder.getUrl() });
  PropertiesService.getScriptProperties().deleteProperty('order_' + body.orderId);
  return { ok: true };
}

/* helpers */
function rootFolder() {
  var it = DriveApp.getFoldersByName(ROOT_FOLDER_NAME);
  return it.hasNext() ? it.next() : DriveApp.createFolder(ROOT_FOLDER_NAME);
}
function loadMeta(id) {
  var raw = PropertiesService.getScriptProperties().getProperty('order_' + String(id || '').replace(/[^a-f0-9]/g, ''));
  if (!raw) throw new Error('Unknown order');
  return JSON.parse(raw);
}
function clean(obj) {
  var out = {};
  Object.keys(obj).forEach(function (k) {
    if (!LABELS[k] && k !== 'consent') return; // only known fields
    out[k] = String(obj[k]).slice(0, 1500);
  });
  return out;
}
function describe(form, f) {
  var lines = ['ПОРЪЧКА: ' + form, 'Получена: ' + Utilities.formatDate(new Date(), 'Europe/Sofia', 'dd.MM.yyyy HH:mm'), ''];
  Object.keys(LABELS).forEach(function (k) { if (f[k]) lines.push(LABELS[k] + ': ' + f[k]); });
  lines.push('', 'Съгласие за обработка на данни: ' + (f.consent === 'yes' ? 'да' : 'не'));
  return lines.join('\n');
}
function esc(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}
function json(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
