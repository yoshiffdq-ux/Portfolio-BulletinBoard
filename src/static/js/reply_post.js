// ========================================
// 入力バリデーションの追加#157
// ========================================

document.addEventListener("DOMContentLoaded", function () {

    // 入力要素の取得
    const replyBody = document.getElementById("reply-body");

    // 入力要素から逆算したフォームの取得
    const form = replyBody.form;

    // 入力変更時にエラー状態を解除
    replyBody.addEventListener("input", function () {
        replyBody.setCustomValidity("");
    });

    // フォーム送信時
    form.addEventListener("submit", function (event) {

        // レス投稿内容チェック
        const bodyResult = validateReplyContent(
            replyBody.value,
            replyBody.maxLength
        );

        // エラーメッセージの設定
        replyBody.setCustomValidity(bodyResult.error ?? "");

        // エラーが存在する場合
        if (!bodyResult.isValid) {

            // POST送信を中止
            event.preventDefault();

            // ポップアップ表示
            form.reportValidity();
        }
    });
});