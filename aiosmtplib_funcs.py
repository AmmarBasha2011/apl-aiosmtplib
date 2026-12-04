"""مولّد تلقائياً — مكتبة aiosmtplib لـ APL.

مكتبة aiosmtplib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiosmtplib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOSMTPLIB_FUNCS = {
    "يوسمتبليب_ابي_سيند": "aiosmtplib.api.send",
    "يوسمتبليب_اوث_اوث_بلين_ينكود": "aiosmtplib.auth.auth_plain_encode",
    "يوسمتبليب_اوث_اوث_كرامد_5_فيريفي": "aiosmtplib.auth.auth_crammd5_verify",
    "يوسمتبليب_اوث_اوث_كسوث_2_ينكود": "aiosmtplib.auth.auth_xoauth2_encode",
    "يوسمتبليب_اوث_اوث_لوجين_ينكود": "aiosmtplib.auth.auth_login_encode",
    "يوسمتبليب_بروتوكول_SMTP_بروتوكول": "aiosmtplib.protocol.SMTPProtocol",
    "يوسمتبليب_بروتوكول_SMTP_بروتوكول_اقرأ_ريسبونس": "aiosmtplib.protocol.SMTPProtocol.read_response",
    "يوسمتبليب_بروتوكول_SMTP_بروتوكول_اكتب": "aiosmtplib.protocol.SMTPProtocol.write",
    "يوسمتبليب_بروتوكول_SMTP_بروتوكول_بدء_تلس": "aiosmtplib.protocol.SMTPProtocol.start_tls",
    "يوسمتبليب_بروتوكول_SMTP_بروتوكول_بيانات_ريسيفيد": "aiosmtplib.protocol.SMTPProtocol.data_received",
    "يوسمتبليب_بروتوكول_SMTP_بروتوكول_كونيكتيون_لوست": "aiosmtplib.protocol.SMTPProtocol.connection_lost",
    "يوسمتبليب_بروتوكول_SMTP_بروتوكول_كونيكتيون_ماد": "aiosmtplib.protocol.SMTPProtocol.connection_made",
    "يوسمتبليب_بروتوكول_SMTP_بروتوكول_يكسيكوت_بيانات_كوماند": "aiosmtplib.protocol.SMTPProtocol.execute_data_command",
    "يوسمتبليب_بروتوكول_SMTP_بروتوكول_يكسيكوت_كوماند": "aiosmtplib.protocol.SMTPProtocol.execute_command",
    "يوسمتبليب_بروتوكول_SMTP_بروتوكول_يوف_ريسيفيد": "aiosmtplib.protocol.SMTPProtocol.eof_received",
    "يوسمتبليب_بروتوكول_فلو_كونترول_ميكسين": "aiosmtplib.protocol.FlowControlMixin",
    "يوسمتبليب_بروتوكول_فلو_كونترول_ميكسين_باوس_وريتينج": "aiosmtplib.protocol.FlowControlMixin.pause_writing",
    "يوسمتبليب_بروتوكول_فلو_كونترول_ميكسين_ريسوم_وريتينج": "aiosmtplib.protocol.FlowControlMixin.resume_writing",
    "يوسمتبليب_بروتوكول_فلو_كونترول_ميكسين_كونيكتيون_لوست": "aiosmtplib.protocol.FlowControlMixin.connection_lost",
    "يوسمتبليب_بروتوكول_نورماليز_ميساج_سطر_يندينجس": "aiosmtplib.protocol.normalize_message_line_endings",
    "يوسمتبليب_تيبينج_SMTP_ستاتوس": "aiosmtplib.typing.SMTPStatus",
    "يوسمتبليب_تيبينج_افتراضي": "aiosmtplib.typing.Default",
    "يوسمتبليب_ريسبونس_SMTP_ريسبونس": "aiosmtplib.response.SMTPResponse",
    "يوسمتبليب_سمتب_SMTP": "aiosmtplib.smtp.SMTP",
    "يوسمتبليب_سمتب_SMTP_أغلق": "aiosmtplib.smtp.SMTP.close",
    "يوسمتبليب_سمتب_SMTP_اوث_بلين": "aiosmtplib.smtp.SMTP.auth_plain",
    "يوسمتبليب_سمتب_SMTP_اوث_كرامد_5": "aiosmtplib.smtp.SMTP.auth_crammd5",
    "يوسمتبليب_سمتب_SMTP_اوث_كسوث_2": "aiosmtplib.smtp.SMTP.auth_xoauth2",
    "يوسمتبليب_سمتب_SMTP_اوث_لوجين": "aiosmtplib.smtp.SMTP.auth_login",
    "يوسمتبليب_سمتب_SMTP_بيانات": "aiosmtplib.smtp.SMTP.data",
    "يوسمتبليب_سمتب_SMTP_جلب_ترانسبورت_معلومات": "aiosmtplib.smtp.SMTP.get_transport_info",
    "يوسمتبليب_سمتب_SMTP_رسيت": "aiosmtplib.smtp.SMTP.rset",
    "يوسمتبليب_سمتب_SMTP_ركبت": "aiosmtplib.smtp.SMTP.rcpt",
    "يوسمتبليب_سمتب_SMTP_ستارتلس": "aiosmtplib.smtp.SMTP.starttls",
    "يوسمتبليب_سمتب_SMTP_سوبورتس_يكستينسيون": "aiosmtplib.smtp.SMTP.supports_extension",
    "يوسمتبليب_سمتب_SMTP_سيند_ميساج": "aiosmtplib.smtp.SMTP.send_message",
    "يوسمتبليب_سمتب_SMTP_سيند_ميساج_تزامن": "aiosmtplib.smtp.SMTP.send_message_sync",
    "يوسمتبليب_سمتب_SMTP_سيندميل": "aiosmtplib.smtp.SMTP.sendmail",
    "يوسمتبليب_سمتب_SMTP_سيندميل_تزامن": "aiosmtplib.smtp.SMTP.sendmail_sync",
    "يوسمتبليب_سمتب_SMTP_فرفي": "aiosmtplib.smtp.SMTP.vrfy",
    "يوسمتبليب_سمتب_SMTP_كونيكت": "aiosmtplib.smtp.SMTP.connect",
    "يوسمتبليب_سمتب_SMTP_كويت": "aiosmtplib.smtp.SMTP.quit",
    "يوسمتبليب_سمتب_SMTP_لوجين": "aiosmtplib.smtp.SMTP.login",
    "يوسمتبليب_سمتب_SMTP_ميل": "aiosmtplib.smtp.SMTP.mail",
    "يوسمتبليب_سمتب_SMTP_نوب": "aiosmtplib.smtp.SMTP.noop",
    "يوسمتبليب_سمتب_SMTP_هيلب": "aiosmtplib.smtp.SMTP.help",
    "يوسمتبليب_سمتب_SMTP_هيلو": "aiosmtplib.smtp.SMTP.helo",
    "يوسمتبليب_سمتب_SMTP_يكسبن": "aiosmtplib.smtp.SMTP.expn",
    "يوسمتبليب_سمتب_SMTP_يكسيكوت_كوماند": "aiosmtplib.smtp.SMTP.execute_command",
    "يوسمتبليب_سمتب_SMTP_يهلو": "aiosmtplib.smtp.SMTP.ehlo",
    "يوسمتبليب_يرورس_SMTP_استثناء": "aiosmtplib.errors.SMTPException",
    "يوسمتبليب_يرورس_SMTP_اقرأ_مهلة_خطأ": "aiosmtplib.errors.SMTPReadTimeoutError",
    "يوسمتبليب_يرورس_SMTP_اوثينتيكاتيون_خطأ": "aiosmtplib.errors.SMTPAuthenticationError",
    "يوسمتبليب_يرورس_SMTP_بيانات_خطأ": "aiosmtplib.errors.SMTPDataError",
    "يوسمتبليب_يرورس_SMTP_ريسبونس_استثناء": "aiosmtplib.errors.SMTPResponseException",
    "يوسمتبليب_يرورس_SMTP_ريسيبينت_ريفوسيد": "aiosmtplib.errors.SMTPRecipientRefused",
    "يوسمتبليب_يرورس_SMTP_ريسيبينتس_ريفوسيد": "aiosmtplib.errors.SMTPRecipientsRefused",
    "يوسمتبليب_يرورس_SMTP_سيرفير_ديسكونيكتيد": "aiosmtplib.errors.SMTPServerDisconnected",
    "يوسمتبليب_يرورس_SMTP_سيندير_ريفوسيد": "aiosmtplib.errors.SMTPSenderRefused",
    "يوسمتبليب_يرورس_SMTP_كونيكت_خطأ": "aiosmtplib.errors.SMTPConnectError",
    "يوسمتبليب_يرورس_SMTP_كونيكت_ريسبونس_خطأ": "aiosmtplib.errors.SMTPConnectResponseError",
    "يوسمتبليب_يرورس_SMTP_كونيكت_مهلة_خطأ": "aiosmtplib.errors.SMTPConnectTimeoutError",
    "يوسمتبليب_يرورس_SMTP_مهلة_خطأ": "aiosmtplib.errors.SMTPTimeoutError",
    "يوسمتبليب_يرورس_SMTP_نوت_سوبورتيد": "aiosmtplib.errors.SMTPNotSupported",
    "يوسمتبليب_يرورس_SMTP_هيلو_خطأ": "aiosmtplib.errors.SMTPHeloError",
    "يوسمتبليب_يسمتب_بارس_يسمتب_يكستينسيونس": "aiosmtplib.esmtp.parse_esmtp_extensions",
    "يوسمتبليب_يميل_بارس_ادريس": "aiosmtplib.email.parse_address",
    "يوسمتبليب_يميل_سطّح_ميساج": "aiosmtplib.email.flatten_message",
    "يوسمتبليب_يميل_كوت_ادريس": "aiosmtplib.email.quote_address",
    "يوسمتبليب_يميل_يكستراكت_ادريسيس": "aiosmtplib.email.extract_addresses",
    "يوسمتبليب_يميل_يكستراكت_ريسيبينتس": "aiosmtplib.email.extract_recipients",
    "يوسمتبليب_يميل_يكستراكت_سيندير": "aiosmtplib.email.extract_sender",
}

AIOSMTPLIB_CONSTS = {
    "يوسمتبليب_ابي_افتراضي_مهلة": "aiosmtplib.api.DEFAULT_TIMEOUT",
    "يوسمتبليب_بروتوكول_MAX_LINE_طول": "aiosmtplib.protocol.MAX_LINE_LENGTH",
    "يوسمتبليب_بروتوكول_MAX_ريسبونس_طول": "aiosmtplib.protocol.MAX_RESPONSE_LENGTH",
    "يوسمتبليب_سمتب_SMTP_PORT": "aiosmtplib.smtp.SMTP_PORT",
    "يوسمتبليب_سمتب_SMTP_TLS_PORT": "aiosmtplib.smtp.SMTP_TLS_PORT",
    "يوسمتبليب_سمتب_SMTP_ستارتلس_PORT": "aiosmtplib.smtp.SMTP_STARTTLS_PORT",
    "يوسمتبليب_سمتب_افتراضي_مهلة": "aiosmtplib.smtp.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['aiosmtplib', 'aiosmtplib.api', 'aiosmtplib.auth', 'aiosmtplib.email', 'aiosmtplib.errors', 'aiosmtplib.esmtp', 'aiosmtplib.protocol', 'aiosmtplib.response', 'aiosmtplib.smtp', 'aiosmtplib.typing']
IMPORT_CHECK = r"(?<![\w.])(?:aiosmtplib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOSMTPLIB_HELP = [
    "# aiosmtplib - مكتبة aiosmtplib للغة APL",
]

_AIOSMTPLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiosmtplib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOSMTPLIB_CONSTS:
        return AIOSMTPLIB_CONSTS[word]
    if word in AIOSMTPLIB_FUNCS:
        return AIOSMTPLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOSMTPLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOSMTPLIB_TOKEN.sub(_aiosmtplib_replace, text)
