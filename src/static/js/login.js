// ========================================
// 入力バリデーションの追加#157
// ========================================

document.addEventListener("DOMContentLoaded", function () {

    // 入力要素の取得
    const userId = document.getElementById("id");
    const password = document.getElementById("pass");

    // 入力要素から逆算したフォームの取得
    const form = userId.form;

    // 入力変更時にエラー状態を解除
    userId.addEventListener("input", function () {
        userId.setCustomValidity("");
    });

    password.addEventListener("input", function () {
        password.setCustomValidity("");
    });

    // フォーム送信時
    form.addEventListener("submit", function (event) {

        // ユーザーIDチェック
        const idResult = validateUserId(
            userId.value,
            userId.maxLength
        );

        // パスワードチェック
        const passwordResult = validatePassword(
            password.value,
            password.maxLength
        );

        // エラーメッセージの設定
        // 今回はポップアップ形式にてエラーを表示する形式を採用
        userId.setCustomValidity(idResult.error ?? "");
        password.setCustomValidity(passwordResult.error ?? "");

        // エラーが存在する場合
        if (!idResult.isValid || !passwordResult.isValid) {
            // POST送信を中止
            event.preventDefault();

            // ポップアップ表示
            form.reportValidity();
        }
    });
});