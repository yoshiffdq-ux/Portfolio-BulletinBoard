// ========================================
// 入力バリデーションの追加#157
// ========================================

// ========================================
// 定数定義
// ========================================

// ログインユーザーID最小文字数
const USER_ID_MIN_LENGTH = 4;
// パスワード最小文字数
const PASSWORD_MIN_LENGTH = 4;
// ユーザーネーム最小文字数
const USER_NAME_MIN_LENGTH = 2;

// スレッドタイトル最小文字数
const THREAD_TITLE_MIN_LENGTH = 4;
// レス投稿内容最小文字数
const REPLY_CONTENT_MIN_LENGTH = 1;

// ユーザーID使用可能文字
// 正規表現にて使える文字を定数化半角英数のみ
const USER_ID_ALLOWED_PATTERN = /^[a-zA-Z0-9_-]+$/;

// パスワード使用可能文字（半角英数字・半角記号）
const PASSWORD_ALLOWED_PATTERN = /^[!-~]+$(?![\s\S])/;
// パスワード必須文字
const PASSWORD_REQUIRED_LETTER_PATTERN = /[a-zA-Z]/;
const PASSWORD_REQUIRED_NUMBER_PATTERN = /[0-9]/;

// ユーザー名禁止文字
// 正規表現にて使えないものを定数化 / \ @ ; , < > ' " 
const USER_NAME_FORBIDDEN_PATTERN = /[/\\@;,<>'"]/;

// 空白文字
const WHITESPACE_PATTERN = /\s/;

// スレッドタイトル禁止文字（改行・タブ）
const THREAD_TITLE_FORBIDDEN_PATTERN = /[\r\n\t]/;


// ========================================
// 共通チェック関数
// ========================================

// 必須入力チェック
function checkRequired(value) {
    return value.trim().length > 0;
}

// 最小文字数チェック
function checkMinLength(value, minLength) {
    return value.length >= minLength;
}

// 最大文字数チェック
function checkMaxLength(value, maxLength) {
    return value.length <= maxLength;
}

// 使用可能文字チェック
function checkAllowedCharacters(value, pattern) {
    return pattern.test(value);
}

// 必須文字チェック
function checkRequiredCharacters(value, pattern) {
    return pattern.test(value);
}

// 禁止文字チェック
function checkForbiddenCharacters(value, pattern) {
    return !pattern.test(value);
}

// 空白文字チェック
function checkWhitespace(value) {
    return !WHITESPACE_PATTERN.test(value);
}

// 空白文字除去
function removeWhitespace(value) {
    return value.replace(/\s/g, "");
}


// ========================================
// 入力項目別関数
// ========================================

// ユーザーIDチェック
function validateUserId(value, maxLength) {

    if (!checkRequired(value)) {
        return {
            isValid: false,
            error: "ユーザーIDを入力してください。"
        };
    }

    if (!checkMinLength(value, USER_ID_MIN_LENGTH)) {
        return {
            isValid: false,
            error: "ユーザーIDは4文字以上で入力してください。"
        };
    }

    if (!checkMaxLength(value, maxLength)) {
        return {
            isValid: false,
            error: `ユーザーIDは${maxLength}文字以内で入力してください。`
        };
    }

    if (!checkAllowedCharacters(value, USER_ID_ALLOWED_PATTERN)) {
        return {
            isValid: false,
            error: "ユーザーIDに使用できる文字は、半角英数字と「_」「-」のみです。"
        };
    }

    return {
        isValid: true,
        error: null
    };
}


// パスワードチェック
function validatePassword(value, maxLength) {

    if (!checkRequired(value)) {
        return {
            isValid: false,
            error: "パスワードを入力してください。"
        };
    }

    if (!checkMinLength(value, PASSWORD_MIN_LENGTH)) {
        return {
            isValid: false,
            error: "パスワードは4文字以上で入力してください。"
        };
    }

    if (!checkMaxLength(value, maxLength)) {
        return {
            isValid: false,
            error: `パスワードは${maxLength}文字以内で入力してください。`
        };
    }

    if (!checkAllowedCharacters(value, PASSWORD_ALLOWED_PATTERN)) {
        return {
            isValid: false,
            error: "パスワードに使用できる文字は、半角英数字と半角記号のみです。"
        };
    }

    if (
        !checkRequiredCharacters(value, PASSWORD_REQUIRED_LETTER_PATTERN) ||
        !checkRequiredCharacters(value, PASSWORD_REQUIRED_NUMBER_PATTERN)
    ) {
        return {
            isValid: false,
            error: "パスワードには半角英字と半角数字をそれぞれ1文字以上含めてください。"
        };
    }

    return {
        isValid: true,
        error: null
    };
}


// ユーザー名チェック
// 備考：現在は使用しない。今後の機能追加に備えて保持する。
function validateUserName(value, maxLength) {

    if (!checkRequired(value)) {
        return {
            isValid: false,
            error: "ユーザー名を入力してください。"
        };
    }

    if (!checkMinLength(value, USER_NAME_MIN_LENGTH)) {
        return {
            isValid: false,
            error: "ユーザー名は2文字以上で入力してください。"
        };
    }

    if (!checkMaxLength(value, maxLength)) {
        return {
            isValid: false,
            error: `ユーザー名は${maxLength}文字以内で入力してください。`
        };
    }

    if (!checkForbiddenCharacters(value, USER_NAME_FORBIDDEN_PATTERN)) {
        return {
            isValid: false,
            error: "ユーザー名には次の半角記号を使用できません： / \\ @ ; , < > ' \""
        };
    }

    if (!checkWhitespace(value)) {
        return {
            isValid: false,
            error: "ユーザー名に空白文字は使用できません。"
        };
    }

    return {
        isValid: true,
        error: null
    };
}

// スレッドタイトルチェック
function validateThreadTitle(value, maxLength) {

    // 必須入力チェック
    if (!checkRequired(value)) {
        return {
            isValid: false,
            error: "スレッドタイトルを入力してください。"
        };
    }

    // 最小文字数チェック（空白文字を除く）
    if (!checkMinLength(removeWhitespace(value), THREAD_TITLE_MIN_LENGTH)) {
        return {
            isValid: false,
            error: "スレッドタイトルは空白を除いて4文字以上で入力してください。"
        };
    }

    // 最大文字数チェック
    if (!checkMaxLength(value, maxLength)) {
        return {
            isValid: false,
            error: `スレッドタイトルは${maxLength}文字以内で入力してください。`
        };
    }

    // 禁止文字チェック
    if (!checkForbiddenCharacters(value, THREAD_TITLE_FORBIDDEN_PATTERN)) {
        return {
            isValid: false,
            error: "スレッドタイトルには改行やタブを使用できません。"
        };
    }

    return {
        isValid: true,
        error: null
    };
}


// レス投稿内容チェック
function validateReplyContent(value, maxLength) {

    // 必須入力チェック
    if (!checkRequired(value)) {
        return {
            isValid: false,
            error: "投稿内容を入力してください。"
        };
    }

    // 最小文字数チェック（空白文字を除く）
    if (!checkMinLength(removeWhitespace(value), REPLY_CONTENT_MIN_LENGTH)) {
        return {
            isValid: false,
            error: "投稿内容は空白を除いて1文字以上で入力してください。"
        };
    }

    // 最大文字数チェック
    if (!checkMaxLength(value, maxLength)) {
        return {
            isValid: false,
            error: `投稿内容は${maxLength}文字以内で入力してください。`
        };
    }

    return {
        isValid: true,
        error: null
    };
}