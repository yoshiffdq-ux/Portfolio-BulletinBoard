// ========================================
// 入力バリデーションの追加#157
// ========================================
document.addEventListener("DOMContentLoaded", function () {

    // 入力要素の取得
    const threadTitle = document.getElementById("thread-title");
    const threadBody = document.getElementById("thread-body");

    // フォームの取得
    const form = threadTitle.form;

    // 入力変更時にエラー状態を解除
    threadTitle.addEventListener("input", function () {
        threadTitle.setCustomValidity("");
    });

    threadBody.addEventListener("input", function () {
        threadBody.setCustomValidity("");
    });

    // フォーム送信時
    form.addEventListener("submit", function (event) {

        // スレッドタイトルチェック
        const titleResult = validateThreadTitle(
            threadTitle.value,
            threadTitle.maxLength
        );

        // レス投稿内容チェック
        const bodyResult = validateReplyContent(
            threadBody.value,
            threadBody.maxLength
        );

        // エラーメッセージの設定
        threadTitle.setCustomValidity(titleResult.error ?? "");
        threadBody.setCustomValidity(bodyResult.error ?? "");

        // エラーが存在する場合
        if (!titleResult.isValid || !bodyResult.isValid) {

            // POST送信を中止
            event.preventDefault();

            // ポップアップ表示
            form.reportValidity();
        }
    });
});