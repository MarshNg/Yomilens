# -*- coding: utf-8 -*-
"""Words to try in a dictionary, shown in the sidebar as buttons.

Everyday words come first when the dictionary has them. A dictionary on one subject
(medicine, tarot, idioms, names) gets words of that subject. Any other dictionary gets
some of its own fuller entries. Every word returned is a headword of that dictionary.
"""
import random
import re
import unicodedata

SAMPLE_ROWS = 80
# A general list fits a dictionary that has at least this share of it.
GENERAL_SHARE = 0.6
SUBJECT_WORDS = 4
# With this many known words, random entries (rare, odd, or rude ones) are left out.
ENOUGH_WORDS = 16


def _words(text):
    return tuple(part.strip() for part in text.split(",") if part.strip())


# (script, words). Latin lists avoid words that several languages share.
_GENERAL = (
    ("han", _words(
        "朋友,快樂,時間,學習,世界,美麗,夢想,音樂,咖啡,旅行,天氣,健康,聰明,努力,故事,"
        "幸福,圖書館,覺得,認真,機會,習慣,經驗,溫柔,緣分,熱鬧,麻煩,勇敢,安靜,回憶,決定")),
    ("han", _words(
        "朋友,快乐,时间,学习,世界,美丽,梦想,音乐,咖啡,旅行,天气,健康,聪明,努力,故事,"
        "幸福,图书馆,觉得,认真,机会,习惯,经验,温柔,缘分,热闹,麻烦,勇敢,安静,回忆,决定")),
    ("kana", _words(
        "友達,食べる,美しい,時間,勉強,世界,夢,音楽,旅行,天気,元気,楽しい,頑張る,物語,幸せ,"
        "図書館,思い出,優しい,懐かしい,桜,約束,笑う,忘れる,静か,大切,綺麗,面白い,始める,気持ち,季節")),
    ("hangul", _words(
        "친구,사랑,시간,공부,세계,꿈,음악,여행,날씨,건강,행복,이야기,도서관,아름답다,재미있다,"
        "먹다,기억,약속,웃다,노력,마음,바람,하늘,바다,가족,걱정,조용하다,소중하다,느끼다,계절")),
    ("latin", _words(
        "beautiful,happy,friend,because,dream,learn,journey,remember,curious,whisper,"
        "kindness,adventure,forget,laugh,brave,quiet,gather,thunder,gentle,wonder,"
        "sunrise,promise,wander,belief,choose,freedom,cheerful,imagine,yesterday,wisdom")),
    ("latin", _words(
        "bạn bè,hạnh phúc,thời gian,học tập,thế giới,ước mơ,âm nhạc,cà phê,du lịch,thời tiết,"
        "sức khỏe,thông minh,cố gắng,câu chuyện,thư viện,yêu thương,kỷ niệm,gia đình,dịu dàng,cơ hội,"
        "thói quen,kinh nghiệm,yên tĩnh,dũng cảm,quê hương,duyên,nhớ,mưa,đẹp,vui")),
    ("latin", _words(
        "ami,bonheur,temps,apprendre,monde,rêve,musique,voyage,santé,histoire,"
        "bibliothèque,beau,heureux,oublier,rire,souvenir,doux,courage,toujours,aimer,"
        "papillon,lumière,maison,chercher,espoir,ciel,pluie,manger,jamais,fenêtre")),
    ("latin", _words(
        "Freund,Glück,Zeit,lernen,Welt,Traum,Musik,Reise,Wetter,Gesundheit,"
        "Geschichte,schön,glücklich,vergessen,lachen,Erinnerung,ruhig,mutig,Liebe,Schmetterling,"
        "Himmel,Regen,Heimat,Freiheit,suchen,Hoffnung,immer,gemütlich,Sehnsucht,Fenster")),
    ("latin", _words(
        "amigo,felicidad,tiempo,aprender,mundo,sueño,viaje,salud,historia,biblioteca,"
        "hermoso,feliz,olvidar,reír,recuerdo,tranquilo,valiente,siempre,querer,mariposa,"
        "cielo,lluvia,ciudad,buscar,esperanza,ventana,corazón,luna,nunca,hablar")),
    ("latin", _words(
        "amico,felicità,tempo,imparare,mondo,sogno,viaggio,salute,storia,biblioteca,"
        "bello,felice,dimenticare,ridere,ricordo,tranquillo,coraggio,sempre,amare,farfalla,"
        "cielo,pioggia,città,cercare,speranza,finestra,cuore,luna,mangiare,parlare")),
    ("latin", _words(
        "amigo,felicidade,tempo,aprender,mundo,sonho,viagem,saúde,história,biblioteca,"
        "bonito,feliz,esquecer,rir,lembrança,tranquilo,coragem,sempre,amar,borboleta,"
        "céu,chuva,cidade,procurar,esperança,janela,coração,lua,saudade,falar")),
    ("latin", _words(
        "teman,bahagia,waktu,belajar,dunia,mimpi,musik,perjalanan,cuaca,kesehatan,"
        "cerita,perpustakaan,cantik,lupa,tertawa,kenangan,tenang,berani,cinta,kupu-kupu,"
        "langit,hujan,rumah,mencari,harapan,jendela,hati,bulan,makan,keluarga")),
    ("latin", _words(
        "amicus,amor,tempus,disco,mundus,somnium,musica,iter,salus,historia,"
        "pulcher,felix,rideo,memoria,quietus,fortis,semper,amo,papilio,caelum,"
        "pluvia,domus,quaero,spes,fenestra,cor,luna,libertas,veritas,sapientia")),
    ("cyrillic", _words(
        "друг,счастье,время,учиться,мир,мечта,музыка,путешествие,погода,здоровье,"
        "история,библиотека,красивый,забыть,смеяться,воспоминание,тихий,смелый,любовь,бабочка,"
        "небо,дождь,дом,искать,надежда,окно,сердце,луна,всегда,семья")),
    ("thai", _words(
        "เพื่อน,ความสุข,เวลา,เรียน,โลก,ความฝัน,ดนตรี,เดินทาง,อากาศ,สุขภาพ,"
        "เรื่อง,ห้องสมุด,สวย,ลืม,หัวเราะ,เงียบ,กล้าหาญ,รัก,ผีเสื้อ,ท้องฟ้า,"
        "ฝน,บ้าน,หา,ความหวัง,หน้าต่าง,หัวใจ,กิน,ครอบครัว,สนุก,อร่อย")),
    ("arabic", _words(
        "دوست,دل,جهان,خواب,کتاب,باغ,آسمان,باران,خانه,امید,پنجره,ماه,گل,شب,روز,عشق,"
        "زمان,سفر,پروانه,دریا,آفتاب,زیبا,شادی,بلبل,ستاره")),
    ("greek", _words(
        "φίλος,λόγος,χρόνος,κόσμος,σοφία,ψυχή,ἀγάπη,ἀλήθεια,ἐλευθερία,θάλασσα,"
        "οὐρανός,ἥλιος,σελήνη,καλός,μουσική,ὄνειρον,οἶκος,ἐλπίς,καρδία,ἄνθρωπος,"
        "φύσις,ἀρετή,ποταμός,ἵππος,μνήμη")),
)

_KANJI = tuple("水火山川日月人木花雨雪心愛夢空海星風春夏秋冬食飲見聞話読書学生友道力美楽光音")

_SUBJECTS = (
    ("han", _KANJI),  # single characters, for a character dictionary
    ("latin", _words(
        "The Fool,The Magician,The High Priestess,The Lovers,The Hermit,Wheel of Fortune,"
        "Death,The Tower,The Star,The Moon,The Sun,The World,Ace of Cups,Queen of Wands,"
        "Three of Swords,Ten of Pentacles")),
    ("latin", _words(
        "Gã Khờ,Nhà Ảo Thuật,Nữ Tư Tế,Hoàng Đế,Nữ Hoàng,Giáo Hoàng,Cỗ Xe,Ẩn Sĩ,Công Lý,Tiết Độ,"
        "Tòa Tháp,Ngôi Sao,Mặt Trăng,Mặt Trời,Thế Giới,Sức Mạnh,Bánh Xe Số Phận,Tình Nhân,"
        "Người Treo Ngược,Ác Quỷ,Phán Xét,Vua Cốc,Vua Kiếm")),
    ("latin", _words(
        "Aorta,Femur,Heart,Humerus,Liver,Mandible,Pancreas,Patella,Scapula,Skull,Spleen,Sternum,"
        "Stomach,Tibia,Trachea,Diaphragm,Hippocampus,Cerebellum,Biceps brachii,Sciatic nerve,"
        "Left lung,Right kidney,Vagus nerve,Thyroid gland,Clavicle")),
    ("latin", _words(
        "Asthma,Migraine,Pneumonia,Diabetes,Anemia,Hypertension,Fever,Stroke,Psoriasis,Jaundice,"
        "Appendicitis,Tachycardia,Eczema,Insomnia,Tuberculosis,Measles,Malaria,Cholera,Influenza,"
        "Impetigo,Acne,Vertigo,Seizure,Edema,Cough,Headache,Scabies,Ringworm,Rabies,Anthrax")),
    ("latin", _words(
        "viêm phổi,viêm xoang,đau đầu,cao huyết áp,tăng huyết áp,đái tháo đường,hen phế quản,"
        "thiếu máu,đột quỵ,nhồi máu cơ tim,viêm gan,sỏi thận,sốt xuất huyết,viêm ruột thừa,"
        "loãng xương,mất ngủ,động kinh,trầm cảm,sốt,ho,vàng da,phù,chóng mặt")),
    ("han", _words(
        "肺炎,糖尿病,高血壓,氣喘,貧血,中風,癌症,心臟病,白內障,骨折,過敏,感冒,肝炎,失眠,"
        "偏頭痛,心肌梗塞,骨質疏鬆,霍亂,麻疹,痛風")),
    ("han", _words(
        "普拿疼,阿斯匹靈,胰島素,葡萄糖,維他命,鼻炎,止痛,感冒")),
    ("han", _words(
        "一石二鳥,畫蛇添足,守株待兔,井底之蛙,對牛彈琴,半途而廢,自相矛盾,塞翁失馬,"
        "亡羊補牢,杯弓蛇影,破釜沉舟,狐假虎威,愚公移山,刻舟求劍,掩耳盜鈴,葉公好龍,"
        "臥薪嘗膽,一鳴驚人,青出於藍,胸有成竹")),
    ("kana", _words(
        "田中,佐藤,鈴木,高橋,山本,中村,小林,渡辺,東京,京都,大阪,北海道,富士山,太郎,花子,"
        "桜,陽子,翔太,美咲,宮崎駿")),
)

_SCRIPTS = (
    ("kana", re.compile(r"[\u3040-\u30ff]")),
    ("hangul", re.compile(r"[\u1100-\u11ff\u3130-\u318f\uac00-\ud7a3]")),
    ("han", re.compile(r"[\u3400-\u9fff\uf900-\ufaff]")),
    ("thai", re.compile(r"[\u0e00-\u0e7f]")),
    ("cyrillic", re.compile(r"[\u0400-\u04ff]")),
    ("arabic", re.compile(r"[\u0600-\u06ff\ufb50-\ufdff\ufe70-\ufeff]")),
    ("greek", re.compile(r"[\u0370-\u03ff\u1f00-\u1fff]")),
    ("latin", re.compile(r"[A-Za-z\u00c0-\u024f\u1e00-\u1eff]")),
)
_ODD = re.compile(r"[0-9()\[\]{}<>/\\|,;:.!?=+*&%#@\"“”（）「」、。…]|^[\-–'’~]|[\-–'’~]$")


def _script(term):
    return next((name for name, pattern in _SCRIPTS if pattern.search(term)), "")


def _tidy(term):
    """A headword worth showing as a button: short, without numbers or punctuation."""
    if not term or term != unicodedata.normalize("NFC", term).strip() or _ODD.search(term):
        return False
    if _script(term) in ("han", "kana", "hangul"):
        return 2 <= len(term) <= 8
    return 3 <= len(term) <= 26 and term.count(" ") <= 2


def _present(db, source_id, words):
    """The words that are headwords of the dictionary, in their given order."""
    spellings = {}
    for word in words:
        for form in (word, word.lower(), word[:1].upper() + word[1:]):
            spellings.setdefault(form, word)
    marks = ",".join("?" * len(spellings))
    # "+" keeps SQLite on the headword index; the other one reads the whole dictionary.
    found = {}
    for (term,) in db.execute(
        f"SELECT DISTINCT term FROM term WHERE term IN ({marks}) AND +source_id=?",
        (*spellings, source_id),
    ):
        word = spellings[term]
        if word not in found or term == word:
            found[word] = term
    return [found[word] for word in words if word in found]


def _random_rows(db, source_id, pick):
    low, high = db.execute(
        "SELECT MIN(rowid), MAX(rowid) FROM term WHERE source_id=?", (source_id,)
    ).fetchone()
    if low is None:
        return []
    rows = {}
    for _ in range(SAMPLE_ROWS):
        row = db.execute(
            "SELECT term, LENGTH(gloss) FROM term WHERE source_id=? AND rowid>=? ORDER BY rowid LIMIT 1",
            (source_id, pick.randint(low, high)),
        ).fetchone()
        if row and row[0]:
            rows[row[0]] = max(int(row[1] or 0), rows.get(row[0], 0))
    return list(rows.items())


def _kanji(db, source_id, pick):
    marks = ",".join("?" * len(_KANJI))
    found = [row[0] for row in db.execute(
        f"SELECT DISTINCT character FROM kanji WHERE character IN ({marks}) AND +source_id=?",
        (*_KANJI, source_id),
    )]
    if not found:
        found = [row[0] for row in db.execute(
            "SELECT DISTINCT character FROM kanji WHERE source_id=? LIMIT 40", (source_id,)
        )]
    pick.shuffle(found)
    return found


def for_dictionary(db, source_id, limit=40, pick=random):
    """Up to `limit` headwords of one dictionary, the best ones to try first."""
    rows = _random_rows(db, source_id, pick)
    if not rows:
        return _kanji(db, source_id, pick)[:limit]
    counts = {}
    for term, _size in rows:
        counts[_script(term)] = counts.get(_script(term), 0) + 1
    scripts = {name for name, count in counts.items() if name and count >= 0.15 * len(rows)}
    if "kana" in scripts:
        scripts.discard("han")

    general = {}
    for script, words in _GENERAL:
        if script in scripts:
            found = _present(db, source_id, words)
            if len(found) >= GENERAL_SHARE * len(words) and len(found) > len(general.get(script, ())):
                general[script] = found
    groups = list(general.values())
    if not groups:
        for script, words in _SUBJECTS:
            if script in scripts:
                found = _present(db, source_id, words)
                if len(found) >= SUBJECT_WORDS:
                    groups.append(found)
        groups = sorted(groups, key=len, reverse=True)[:3]
    for group in groups:
        pick.shuffle(group)
    out = _in_turn(groups)

    if len(out) >= ENOUGH_WORDS:
        return out[:limit]
    # Too few known words: add entries of its own, the fuller half of the random ones.
    own = sorted((row for row in rows if _tidy(row[0])), key=lambda row: -row[1])
    own = [term for term, _size in own[:max(12, len(own) // 2)]]
    pick.shuffle(own)
    return list(dict.fromkeys(out + own))[:limit]


def _in_turn(groups):
    """One from each list, then the next from each, until all are used."""
    return [group[i] for i in range(max(map(len, groups), default=0)) for group in groups if i < len(group)]


def mixed(lists, limit=40):
    """Words of several dictionaries together, without repeats."""
    return list(dict.fromkeys(_in_turn(lists)))[:limit]
