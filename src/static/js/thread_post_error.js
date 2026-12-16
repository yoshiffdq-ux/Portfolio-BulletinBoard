// スレッド投稿時にスペースが打たれた時の処理

document.getElementById(
    "thread-post-error"
).addEventListener(
    "submit", function(
        event
    ){

    const title = document.getElementById(
        "thread-title").value.trim();
    const body = document.getElementById(
        "thread-body").value.trim();

    if(title === "" || body === ""){

        // POST送信を中止
        event.preventDefault();

        // エラーメッセージを指定してモーダル表示
        window.openThreadPostErrorDialog(
            "タイトル・本文を正しく入力してください"
        );
    }
});