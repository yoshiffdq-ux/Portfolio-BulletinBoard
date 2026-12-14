
  // ログインエラーダイアログ
     // 外部HTMLを読み込んでページに挿入する
     // fetchを使ってlogin_error.htmlを取得し、dialog-containerに挿入する
    fetch("../../templates/bbs/dialogs/login_error.html") // 呼び出したい先のHTMLファイルのパスを記述する
      .then(response => response.text())
      .then(html => {
		// 呼び出したい先のid名を記述する
        document.getElementById('dialog-container').innerHTML = html;

        // HTMLの挿入が完了してから、要素の取得とイベント登録を行う
        const dialog = document.getElementById('login-err-dialog'); // 呼び出すページのダイアログ名
        const openBtn = document.getElementById('openBtn'); // ダイアログを開くボタンの名称
        const closeBtn = document.getElementById('closeBtn'); // ダイアログを閉じるボタンの名称

        // モーダルとして開く
        openBtn.addEventListener('click', () => {
          dialog.showModal();
        });

        // 閉じる
        closeBtn.addEventListener('click', () => {
          dialog.close();
        });
      })
      .catch(error => console.error('読み込みエラー:', error));

  const loginerrdialog = document.getElementById("login-err-dialog");
  const openLoginerrBtn = document.getElementById("openLoginErrBtn");



  // ログアウト確認ダイアログ
  const logoutdialog = document.getElementById("logout-dialog");
  const openLogoutBtn = document.getElementById("openLogoutBtn");

  openLogoutBtn.addEventListener("click", () => {
    logoutdialog.showModal();
  });

  // スレッド削除確認ダイアログ
  const threadDeleteDialog = document.getElementById("thread-delete-dialog");
  const openThreadDeleteBtn = document.getElementById("openThreadDeleteBtn");

  openThredDeleteBtn.addEventListener("click", () => {
    threadDeleteDialog.showModal();
  });

// スレッド投稿エラーダイアログ
  const threadposterrDialog = document.getElementById("thread-posterr-dialog");
  const openThreadPosterrBtn = document.getElementById("openThreadPosterrBtn");

  openThreadPosterrBtn.addEventListener("click", () => {
    threadposterrDialog.showModal();
  });

// レス削除確認ダイアログ
  const replyDeleteDialog = document.getElementById("reply-delete-dialog");
  const openReplyDeleteBtn = document.getElementById("openReplyDeleteBtn");

  openReplyDeleteBtn.addEventListener("click", () => {
    replyDeleteDialog.showModal();
  });

  // レス投稿エラーダイアログ
  const replyPosterrDialog = document.getElementById("reply-posterr-dialog");
  const openReplyPosterrBtn = document.getElementById("openReplyPosterrBtn");

  openReplyPosterrBtn.addEventListener("click", () => {
    replyPosterrDialog.showModal();
  });
