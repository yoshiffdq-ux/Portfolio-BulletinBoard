// ボタンの連打対策処理
document.addEventListener("DOMContentLoaded" , () => {
    // フォーム要素の取得
    const postForm = document.getElementById("post-confirm-form");

    // フォーム要素取得できなければ戻る
    if(!postForm) return;

    // SubmitタイプのボタンをQueryselectorで検索
    const postSubmitButton = postForm.querySelector(
        "button[type = 'submit']"
    );

    // これも取得できなければ戻る
    if(!postSubmitButton) return;

    // submit(今回は「はい」が押された時の挙動)
    postForm.addEventListener("submit", () => {

        // 投稿確認「はい」ボタンの無効化
        postSubmitButton.disabled = true;

        // ボタンの表示変更
        postSubmitButton.textContent = "投稿なう";
    });
});