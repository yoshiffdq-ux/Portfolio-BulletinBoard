/* ========================================
   開発環境 動作確認処理
   ======================================== */

// HTMLの読み込み完了後に処理を実行
document.addEventListener("DOMContentLoaded", function () {

    // JavaScriptの動作確認対象を取得
    const jsStatus = document.getElementById("js-status");

    // 対象のHTML要素が存在する場合
    if (jsStatus !== null) {

        // 表示内容を変更
        jsStatus.textContent = "正常";

        // 未確認状態のCSSクラスを削除
        jsStatus.classList.remove("status-pending");

        // 正常状態のCSSクラスを追加
        jsStatus.classList.add("status-ok");
    }

    // 開発者ツールのコンソールに出力
    console.log("JavaScriptの動作確認に成功しました。");
});