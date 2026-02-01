function createVoteForm() {
  var form = FormApp.create('THS 2026 年度同學會候選投票');
  // form.addTextItem().setTitle('Email').setRequired(true);
  form.addTextItem().setTitle('Your name').setRequired(true);
  form.addTextItem().setTitle('人數').setRequired(true);
  form.addTextItem().setTitle('候選住宿').setRequired(true).setHelpText('由前端傳送');
  form.addTextItem().setTitle('時間 availability').setRequired(true);
  form.addParagraphTextItem().setTitle('備註');
  
  Logger.log('Form Created!');
  Logger.log('Published URL: ' + form.getPublishedUrl());
}
