/**
 * Recria · Captura dos quizzes dos checklists
 *
 * Salva cada pessoa na aba do quiz que ela respondeu (uma aba por checklist) e avisa por e-mail quando o quiz termina.
 * A linha é criada quando a pessoa começa e completada quando termina, então quem desiste no meio também fica registrado.
 *
 * Instalação:
 *  1. Abra a planilha "Recria - Quiz dos Checklists (leads)" > Extensões > Apps Script.
 *  2. Apague o que estiver lá, cole este código e salve.
 *  3. Execute "autorizar" uma vez e aceite as permissões.
 *  4. Implantar > Nova implantação > App da Web > Executar como: Eu > Quem pode acessar: Qualquer pessoa.
 *  5. Copie o URL e envie para a Claude colocar na página.
 */
var ID_PLANILHA = '1K5dk-GOgqXOXlkaUWoqqjk66Sz-grcIOr-kaQInVBmc';
var EMAIL_AVISO = 'amandarecria@gmail.com';
var ABAS = { 'instagram': '01 Sem Instagram', 'instagram-vendas': '02 Instagram não vende', 'site': '03 Sem site',
  'site-vendas': '04 Site fraco', 'google': '05 Google', 'consultoria': '06 Consultoria', 'mentoria': '07 Mentoria',
  'aprender': '08 E-books e cursos', 'anuncios': '09 Tráfego pago', 'social-media': '10 Social media',
  'atendimento': '11 Atendimento', 'base': '12 Base parada', 'esteira': '13 Esteira' };
var COLUNAS = ['ID', 'Data e hora', 'Nome', 'E-mail', 'WhatsApp', 'Link do WhatsApp', 'Situação', 'Momento', 'Dor', 'Desejo',
  'Investimento', 'Preferência', 'Caminho', 'Indicação', 'Origem (utm)', 'Aceitou contato'];

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(20000);
    var d = JSON.parse(e.postData.contents);
    var nomeAba = ABAS[d.quiz];
    if (!nomeAba || !/^[a-z0-9]{6,30}$/.test(d.id || '') || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(d.email || '') || d.consentimento !== 'sim') {
      return resposta_({ ok: false });
    }
    var aba = abaDestino_(nomeAba);
    var zap = String(d.whatsapp || '').replace(/\D/g, '');
    if (zap.length === 10 || zap.length === 11) zap = '55' + zap;
    var linha = [d.id, new Date(), limpar_(d.nome), limpar_(d.email).toLowerCase(), limpar_(d.whatsapp),
      zap ? 'https://wa.me/' + zap : '', d.etapa === 'fim' ? 'Terminou' : 'Começou', limpar_(d.momento), limpar_(d.dor),
      limpar_(d.desejo), limpar_(d.investimento), limpar_(d.preferencia), limpar_(d.caminho), limpar_(d.indicacao), limpar_(d.utm), 'Sim'];
    var achou = aba.getRange('A:A').createTextFinder(d.id).matchEntireCell(true).findNext();
    if (achou) {
      if (d.etapa === 'fim') aba.getRange(achou.getRow(), 1, 1, linha.length).setValues([linha]);
    } else {
      aba.appendRow(linha);
    }
    if (d.etapa === 'fim') {
      MailApp.sendEmail(EMAIL_AVISO, 'Quiz respondido: ' + nomeAba + ' · ' + limpar_(d.caminho),
        COLUNAS.map(function (c, i) { return c + ': ' + linha[i]; }).join('\n'));
    }
    return resposta_({ ok: true });
  } catch (err) {
    return resposta_({ ok: false, erro: String(err) });
  } finally {
    try { lock.releaseLock(); } catch (x) {}
  }
}

function abaDestino_(nome) {
  var p = SpreadsheetApp.openById(ID_PLANILHA);
  var aba = p.getSheetByName(nome);
  if (!aba) {
    aba = p.insertSheet(nome);
    aba.appendRow(COLUNAS);
    aba.getRange(1, 1, 1, COLUNAS.length).setFontWeight('bold').setBackground('#f3e9cf');
    aba.setFrozenRows(1);
  }
  return aba;
}

/* Texto que começa com = + - @ viraria fórmula na planilha, então ganha um apóstrofo na frente. */
function limpar_(v) {
  var s = String(v === undefined || v === null ? '' : v).replace(/[\r\n\t]+/g, ' ').trim().substring(0, 300);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}

function resposta_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

/** Rode uma vez para autorizar planilha e e-mail. */
function autorizar() {
  SpreadsheetApp.openById(ID_PLANILHA).getName();
  MailApp.getRemainingDailyQuota();
}
