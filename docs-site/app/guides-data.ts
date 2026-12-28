export type Guide = {
  id: string;
  title: string;
  /** One line for the tiles and the top of the guide. */
  summary: string;
  cat: string;
  /** Where the setting is, as clicks inside YomiLens Settings. */
  path?: string[];
  steps: string[];
  tip?: string;
  clips: { file: string; size: [number, number]; caption: string }[];
};

const S: [number, number] = [880, 660];

export const groups: { title: string; note: string; guides: Guide[] }[] = [
  {
    title: "Start here",
    note: "Three guides, and you can look up any word.",
    guides: [
      {
        id: "install-dictionary",
        title: "Install a dictionary",
        summary: "YomiLens looks words up in dictionaries you download. Do this first.",
        cat: "saved",
        path: ["Dictionaries"],
        steps: [
          "In Anki, open **Tools → YomiLens Settings** and choose **Dictionaries**.",
          "Under **What do you want to look up?**, click your language. Use **Explained in** to see only the dictionaries written in a language you read.",
          "Click **Download** and wait for **Installed**. Restart Anki when you have all the dictionaries you want.",
        ],
        tip: "Have a Yomitan or MDX dictionary already? Use **Import ZIP / MDX** on the same page. For languages other than Chinese, Japanese and English, also tick yours under **General → Lookup languages**.",
        clips: [{ file: "install-dictionary", size: S, caption: "Choosing Chinese, then downloading CC-CEDICT." }],
      },
      {
        id: "popup-lookup",
        title: "Select a word",
        summary: "Select text on a card and the dictionary opens next to it.",
        cat: "searching",
        steps: [
          "While you review, drag over a word on the card, or double-click it.",
          "The popup opens when you let go of the mouse. Scroll it to read every meaning.",
          "Click an empty part of the card to close it and keep reviewing.",
        ],
        tip: "Do you often select text just to copy it? Set a **Trigger key** in **General**. The popup then opens only when you also press that key.",
        clips: [{ file: "popup-lookup", size: S, caption: "Selecting 食べられなかった finds the dictionary form, 食べる." }],
      },
      {
        id: "hook-shift",
        title: "Hover and hold Shift",
        summary: "Look words up without selecting anything.",
        cat: "found",
        path: ["General", "Lookup behavior"],
        steps: [
          "Rest the mouse on the first character of a word.",
          "Hold **Shift**. YomiLens finds the whole word for you, also when it is conjugated.",
          "Move to another word and hold **Shift** again.",
        ],
        tip: "Nothing happens? Turn on **Hook + Shift mode** in **General** and click **Save**. It is on for new users, but may be off if you have used YomiLens for a while.",
        clips: [{ file: "hook-shift", size: S, caption: "Holding Shift over two words in the same sentence." }],
      },
    ],
  },
  {
    title: "Go deeper into a word",
    note: "What you can open from inside the popup.",
    guides: [
      {
        id: "nested-popups",
        title: "Popups inside popups",
        summary: "Look up a word in a definition without losing your place.",
        cat: "reading",
        path: ["General", "Lookup behavior"],
        steps: [
          "Set **Popup lookup behavior** to **Open nested popup** and click **Save**.",
          "Open a popup, then select any word in its explanation. A second popup opens on top.",
          "Click **×** to close the top popup, or an empty part of the first one to go back to it.",
        ],
        tip: "Choose **Reuse current popup** if you prefer one window. The arrows at the top then take you back and forward.",
        clips: [{ file: "nested-popups", size: S, caption: "Selecting “salary” inside the entry for 食べる." }],
      },
      {
        id: "kanji-tab",
        title: "Kanji tab",
        summary: "Readings, parts, stroke order and words that use a character.",
        cat: "learned",
        path: ["Kanji & Chinese", "Kanji tools"],
        steps: [
          "Install a kanji dictionary such as **KANJIDIC** from **Dictionaries → Japanese**.",
          "Open a popup and click a character in the large word at the top.",
          "Scroll down for its parts, words that contain it, and other characters built from it. Click any of them to keep exploring.",
        ],
        tip: "If a click does not open the tab, turn on **Open clicked kanji in Kanji tab**. The stroke order picture needs an internet connection.",
        clips: [{ file: "kanji-tab", size: S, caption: "Clicking 食 in the headword." }],
      },
      {
        id: "hanzi-writer",
        title: "Stroke order",
        summary: "Watch each character being written, stroke by stroke.",
        cat: "idle",
        path: ["Kanji & Chinese", "Kanji tools"],
        steps: [
          "Turn on **Enable Hanzi Writer tab** and click **Save**.",
          "Look up a word written in Chinese characters or kanji.",
          "Click the pencil tab. Every character in the word is drawn in its own box.",
        ],
        tip: "To write a character yourself, open its **Kanji tab** and click the pencil there. Stroke data is loaded from the internet.",
        clips: [{ file: "hanzi-writer", size: S, caption: "The writing tab for 論文." }],
      },
      {
        id: "sidebar",
        title: "Lookup sidebar",
        summary: "Keep a dictionary open beside your cards and paste in whole sentences.",
        cat: "searching",
        path: ["General", "Anki's top toolbar"],
        steps: [
          "Click **Yomi** at the right end of Anki's top toolbar.",
          "Type or paste a word or a whole sentence, then press **Enter**.",
          "Click any word in the sentence to look it up.",
        ],
        tip: "Tick **Sidebar mode** to send the words you look up on cards to the sidebar, or **Clipboard** to look up whatever you copy.",
        clips: [{ file: "sidebar", size: [960, 686], caption: "A sentence split into words you can click." }],
      },
    ],
  },
  {
    title: "Hear it and see it",
    note: "These need an internet connection.",
    guides: [
      {
        id: "audio",
        title: "Audio",
        summary: "Hear a word with one click.",
        cat: "listening",
        path: ["Web & Audio", "Buttons beside each word"],
        steps: [
          "Tick **Audio** and click **Save**.",
          "Open a popup and click the speaker beside the word.",
          "To hear every word as soon as you look it up, also tick **Play the audio of the first word when a popup opens**.",
        ],
        tip: "Wrong language? Open the list under **Language for each dictionary** and choose the voice yourself.",
        clips: [{ file: "audio", size: S, caption: "The speaker beside the word plays Google audio." }],
      },
      {
        id: "youglish",
        title: "YouGlish",
        summary: "Hear the word in real videos, with subtitles.",
        cat: "listening",
        path: ["Web & Audio", "Buttons beside each word"],
        steps: [
          "Tick **YouGlish (YG)** and click **Save**.",
          "Open a popup and click **YG** beside the word.",
          "Use the player's buttons to jump to the next video. Click back on Anki to close the window.",
        ],
        tip: "How many videos you get depends on the word and the language.",
        clips: [{ file: "youglish", size: S, caption: "YouGlish results for 論文 in a window inside Anki." }],
      },
      {
        id: "google-images",
        title: "Google Images",
        summary: "See what a word looks like.",
        cat: "found",
        path: ["Web & Audio", "Buttons beside each word"],
        steps: [
          "Tick **Google Images (IMG)** and click **Save**.",
          "Open a popup and click **IMG** beside the word.",
          "Click back on Anki to close the window.",
        ],
        tip: "YomiLens searches in the language of the dictionary. Change it under **Language for each dictionary** if the pictures look off.",
        clips: [{ file: "google-images", size: S, caption: "Google Images for 論文 in a window inside Anki." }],
      },
    ],
  },
  {
    title: "Learn with your own cards",
    note: "Connect the dictionary to your Anki collection.",
    guides: [
      {
        id: "anki-export",
        title: "Make cards from the popup",
        summary: "Click the star to turn a lookup into a new Anki card.",
        cat: "saved",
        path: ["Anki Export"],
        steps: [
          "Choose a **Target Deck** and a **Target Note Type**.",
          "Beside each field, write what goes in it: `{term}` for the word, `{reading}`, `{gloss}` for the meaning, or `{selection}`. Use the name of a field, such as `{Sentence}`, to copy it from the card you are reviewing. Click **Save**.",
          "Open a popup and click the star beside the word. A check mark shows that the card was added.",
        ],
        tip: "`{Cloze:Sentence}` copies the sentence with the word blanked out. `{AnkiCloze:Sentence}` makes a real Anki cloze, for cloze note types.",
        clips: [{ file: "anki-export", size: S, caption: "Filling in four fields, then adding 食べる with the star." }],
      },
      {
        id: "word-status",
        title: "Word status",
        summary: "See at a glance whether you already know a word.",
        cat: "learned",
        path: ["My Cards", "Word status"],
        steps: [
          "Look up a word. The colored row shows **Unknown**, **Seen**, **Known** or **Ignore**.",
          "YomiLens reads this from your cards: **Seen** once you have studied one, **Known** when its interval is long enough.",
          "Click a status to set it yourself. Click it again to follow Anki.",
        ],
        tip: "Choose how many days count as known in **My Cards**. If your words are not found, pick the right field under **Where your words and sentences are**.",
        clips: [{ file: "word-status", size: S, caption: "Marking 食べる as seen, then known, then back to automatic." }],
      },
      {
        id: "example-sentences",
        title: "Sentences from your cards",
        summary: "Find where you have met a word before, in any form.",
        cat: "reading",
        path: ["My Cards", "Example sentences"],
        steps: [
          "Turn on **Show example sentences from my cards** and click **Save**.",
          "Look up a word and scroll down to **From your cards**.",
          "Click **Open** to see the note in Anki's browser.",
        ],
        tip: "Sentences made mostly of words you know come first. If none appear, choose your sentence field under **Where your words and sentences are**.",
        clips: [{ file: "example-sentences", size: S, caption: "食べる finds sentences with 食べました and 食べている." }],
      },
      {
        id: "medical-terms",
        title: "Medical terms and idioms",
        summary: "Underlines terms on your cards. Point at one to look it up.",
        cat: "medicine",
        path: ["My Cards", "Underlines on cards"],
        steps: [
          "Install a dictionary from **Dictionaries → Medicine**, or a Chinese dictionary for idioms.",
          "Turn on **Underline medical terms** or **Underline Chinese idioms** and click **Save**.",
          "Review a card and rest the mouse on an underlined term. You do not need to press a key.",
        ],
        tip: "**Med** and **成語** in Anki's top toolbar switch the underlines on and off while you review.",
        clips: [
          { file: "medical-terms", size: S, caption: "Resting the mouse on “hypertension”." },
          { file: "chinese-idioms", size: S, caption: "The same with the idiom 半途而废." },
        ],
      },
    ],
  },
  {
    title: "Add more information",
    note: "Extra data for each entry.",
    guides: [
      {
        id: "pitch-accent",
        title: "Pitch accent",
        summary: "Show how a Japanese word rises and falls.",
        cat: "listening",
        path: ["Appearance", "Theme and text"],
        steps: [
          "Download **Kanjium Pitch Accents** from **Dictionaries → Japanese**, then restart Anki. You also need a dictionary with meanings, such as JMdict.",
          "In **Appearance**, set **Pitch accent style** to **Graph** or **Compact** and click **Save**.",
          "Look up a word. The pitch appears above its meanings.",
        ],
        clips: [{ file: "pitch-accent", size: S, caption: "Switching from the graph to the compact style." }],
      },
      {
        id: "frequency",
        title: "Word frequency",
        summary: "See how common a word is before you decide to learn it.",
        cat: "idle",
        path: ["Dictionaries"],
        steps: [
          "Download a Yomitan frequency ZIP, such as JPDB, from the page linked below.",
          "Click **Import ZIP / MDX**, choose the file, then restart Anki.",
          "Look up a word. The number beside the dictionary name is its rank, so a small number means a common word.",
        ],
        tip: "No number means that the word is not in that list. Chinese words show their rank in Taiwan without any extra download.",
        clips: [{ file: "frequency", size: S, caption: "食べる is number 184 in JPDB, 熱 is number 969." }],
      },
      {
        id: "add-to-db",
        title: "Add your own entries",
        summary: "Write your own meaning and see it on the next lookup.",
        cat: "saved",
        steps: [
          "Open a popup and click **+** in its top bar, or select text on a card and press **Ctrl+Shift+A**.",
          "Check the word and write its meaning. Press **Enter** to add another definition.",
          "Under **Save to**, choose a dictionary or **Create new dictionary**, then click **Save**.",
        ],
        tip: "To change or remove an entry later, open **Dictionaries → Edit Entries** in the settings.",
        clips: [{ file: "add-to-db", size: S, caption: "Adding a meaning to a personal dictionary called My words." }],
      },
    ],
  },
  {
    title: "Make it yours",
    note: "Change how the popup looks.",
    guides: [
      {
        id: "themes",
        title: "Themes",
        summary: "Ten looks for the popup, light and dark.",
        cat: "tarot",
        path: ["Appearance", "Theme and text"],
        steps: [
          "Open **Appearance**. Each theme is shown as a small popup.",
          "Click the one you like, then click **Save**.",
          "Look up a word to see it on a card.",
        ],
        tip: "The popup keeps its theme when Anki switches between light and dark.",
        clips: [{ file: "themes", size: S, caption: "Changing from YomiLens Cat to YomiLens Cat Night." }],
      },
      {
        id: "popup-resize",
        title: "Popup size",
        summary: "Drag an edge. YomiLens remembers the size.",
        cat: "sleeping",
        path: ["Appearance", "Popup size"],
        steps: [
          "Open a popup and move the mouse to its edge or corner.",
          "Drag until it is the size you want. The next popup opens at the same size.",
          "For an exact size, enter the width and height in **Appearance → Popup size**.",
        ],
        tip: "**Reset size** goes back to 486 × 496 pixels.",
        clips: [{ file: "popup-resize", size: S, caption: "Dragging the bottom right corner." }],
      },
      {
        id: "custom-css",
        title: "Custom CSS",
        summary: "Change any font, color or spacing yourself.",
        cat: "tarot",
        path: ["Appearance", "Custom CSS..."],
        steps: [
          "Open **Appearance** and click **Custom CSS...**",
          "Write your rules on the left. **Insert Example** gives you a starting point.",
          "Click **Preview** to check the result on the right, then **Save CSS**.",
        ],
        tip: "**Save Preset** keeps a set of rules under a name, so you can switch later. CSS written for Yomitan needs changes, because YomiLens uses its own class names.",
        clips: [{ file: "custom-css", size: S, caption: "A larger red headword and larger definitions." }],
      },
    ],
  },
];

export const guides: Guide[] = groups.flatMap((group) => group.guides);
