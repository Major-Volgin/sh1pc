# Arabic script: lines to proofread

The Arabic pack (`pc_port/assets/gamedata/lang/ar.lang`) was retranslated from
the English script. These are the places where the English is ambiguous, a name
has no settled Arabic form, or a choice was a matter of taste. Everything not
listed here was translated with confidence, but has not been read by a second
person yet.

To change a line, edit its key in `ar.lang`: plain Arabic, in reading order.
` / ` below is a line break (`~N` in the file). Keep the `~` codes where they
are, and put a tanween before its alif (قليلًا). The font has fathatan, shadda,
fatha, damma and kasra, one mark to a letter; it has no kasratan, dammatan or
sukun, so a word that needs one has to be reworded. Run
`python pc_port/tools/check_langs.py` after editing.

## 1. Names and terms used throughout

| Key | English | Arabic | Why to check |
|---|---|---|---|
| `MAP7_S03.49` | My daughter will be / the mother of God! | ابنتي ستكون / أم الرب! | The cult's "God" is الرب everywhere, as asked; "the gods" of the old religion is الآلهة (`MAP4_S04.38`). The idiom "thank God" is حمدًا لله. |
| `MAP7_S03.78` | This is a God! | هذا هو الرب! | as above |
| `MAP2_S04.21` | Raw material is White Claudia, / a plant peculiar to the region. | المادة الخام كلوديا البيضاء، / نبتة لا تنمو إلا في المنطقة. | White Claudia: كلوديا البيضاء (the old pack had كلاوديا). |
| `MAP7_S03.61` | Aglaophotis! / I thought I got rid of that! | أغلاوفوتيس! / ظننت أنني تخلصت منه! | Aglaophotis, written as in Greek. |
| `MAP2_S01.29` | Here, the Flauros, / a cage of peace. | خذ، إنه فلوروس، / قفص السلام. | Flauros: فلوروس. An alternative is فلاوروس, nearer the spelling. |
| `MAP7_S03.15` | I was shocked to realize / the talisman of Metraton / was being used. | صُدمت حين أدركت أن طلسم / ميتاترون كان يُستخدم. | Metatron ("Metraton" in the English): ميتاترون. |
| `MAP3_S06.31` | It is the mark of Samael... | إنها علامة سمائيل... | Samael: سمائيل, the usual Arabic spelling of the angel. |
| `ITEM_NAME.56` | Channeling stone | حجر التواصل | Channeling stone (it calls the UFOs): التواصل rather than القنوات or الاستدعاء. |
| `ITEM_NAME.89` | Ring of contract | خاتم العهد | Ring of contract: العهد rather than العقد, which also reads as "necklace". |
| `ITEM_NAME.92` | Crest of Mercury | شعار عطارد | Crest of Mercury: the planet and alchemical sign, so عطارد and not زئبق. |
| `ITEM_NAME.35` | Key of [Woodman] | مفتاح "الحطّاب" | Woodman, from The Wizard of Oz (Tin Woodman). |
| `ITEM_NAME.46` | Key of [Ophiel] | مفتاح "أوفيل" | The Olympic spirits, transliterated. |
| `ITEM_NAME.47` | Key of [Hagith] | مفتاح "هاجيث" | as above |
| `ITEM_NAME.48` | Key of [Phaleg] | مفتاح "فاليغ" | as above |
| `ITEM_NAME.49` | Key of [Bethor] | مفتاح "بيثور" | as above |
| `ITEM_NAME.50` | Key of [Aratron] | مفتاح "أراترون" | as above |
| `MAP2_S01.16` | I've been expecting you. / It was foretold by Gyromancy. | كنت في انتظارك. / أنبأتني بقدومك دوائر العرافة. | Gyromancy: divination by walking in circles. |
| `ITEM_DESC.71` | Square, blue plate / with a picture of / a [Mock Turtle.] | لوح مربع أزرق / عليه صورة / "السلحفاة الزائفة". | Alice in Wonderland names; swap in the ones of the Arabic edition you prefer. |
| `ITEM_DESC.72` | Square, green plate / with a picture of / a [Mad Hatter.] | لوح مربع أخضر / عليه صورة / "صانع القبعات المجنون". | as above |
| `ITEM_DESC.73` | Square, yellow plate / with a picture of / a [Cheshire Cat.] | لوح مربع أصفر / عليه صورة / "قطة شيشاير". | as above |
| `ITEM_DESC.74` | Square, red plate / with a picture of / a [Queen of Hearts.] | لوح مربع أحمر / عليه صورة / "ملكة القلوب". | as above |
| `ITEM_NAME.131` | Hyper Blaster | هايبر بلاستر | Hyper Blaster left as a product name. |
| `MAP1_S03.18` | ...Poltergeists are among these. / Negative emotions, like fear, | ...ومنها الأرواح الصاخبة. / فالمشاعر السلبية، كالخوف | Poltergeists: الأرواح الصاخبة. Another option is الأشباح الضاجّة. |
| `MAP2_S00.40` | Midwich Elementary School | مدرسة ميدويتش الابتدائية | Place and person names, transliterated from the sound. غ is used for G throughout. |
| `MAP2_S02.16` | Alchemilla Hospital | مستشفى ألكيميلا | as above |
| `MAP2_S00.69` | K. Gordon | ك. غوردون | as above |

## 2. Puzzles

The wording has to keep the clue, so check these for sense as well as style.

| Key | English | Arabic | Why to check |
|---|---|---|---|
| `MAP1_S01.23` | [A Tale of Birds Without a Voice] /  / First flew the greedy Pelican, / Eager for the reward, / White wings flailing. /  / Then came a silent Dove, / Flying beyond the Pelican, / As far as he could. | "حكاية طيور بلا صوت" /  / أول من طار البجع الطمّاع، / متلهفًا على الجائزة، / يخفق بجناحيه الأبيضين. /  / ثم جاءت حمامة صامتة، / طارت أبعد من البجع، / إلى أقصى ما تستطيع. | The piano puzzle. The birds must stay distinct, and white or black: pelican, dove, swan are white; raven and crow are black. Arabic calls both of the last two غراب, so they are "large" and "small". Swan is إوزة عراقية (بجعة is common in speech, but is the pelican here). |
| `MAP1_S01.24` | A Raven flies in, / Flying higher than the Dove, / Just to show that he can. /  / A Swan glides in, / To find a peaceful spot, / Next to another bird. | وحلّق غراب كبير، / أعلى من الحمامة، / ليثبت أنه يستطيع. /  / وانسابت إوزة عراقية، / تبحث عن بقعة هادئة، / بجوار طائر آخر. | as above |
| `MAP1_S01.25` | Finally out comes a Crow, / Coming quickly to a stop, / Yawning and then napping. /  / Who will show the way, / Who will be the key, / Who will lead to / The silver reward. | وأخيرًا جاء غراب صغير، / توقف سريعًا، / تثاءب ثم غفا. /  / من يدل على الطريق، / من يكون المفتاح، / من يقود إلى / الجائزة الفضية؟ | as above |
| `MAP1_S00.22` | 10:00 / [Alchemy laboratory] /  / Gold in an old man's palm. / The future hidden in his fist. / Exchange for sage's water. | 10:00 / "مختبر الخيمياء" /  / ذهب في كف عجوز. / المستقبل مخبأ في قبضته. / قايضه بماء الحكيم. | The clock tower riddles. 12:00 is the piano: a "silver guidepost untapped in lost tongues" became an unstruck one whose tongues lost their speech, pointing to the dead keys. |
| `MAP1_S00.23` | 12:00 / [A place with songs and sound] /  / A silver guidepost is / untapped in lost tongues. / Awakening at the ordained order. | 12:00 / "مكان الأغاني والأصوات" /  / دليل من فضة لم يُنقر، / ألسنته فقدت النطق. / يصحو حين يُتبع الترتيب المقدّر. | as above |
| `MAP1_S00.24` | 5:00 / [Darkness that brings / the choking heat] /  / Flames render the silence, / awakening the hungry beast. / Open time's door to beckon prey. | 5:00 / "ظلام يحمل / حرًا خانقًا" /  / اللهب يمزق الصمت / ويوقظ الوحش الجائع. / افتح باب الزمن لاستدراج الفريسة. | as above |
| `MAP7_S01.71` | Names engraved / On a lithograph. / The Grim Reaper's list. | أسماء محفورة / على لوح من حجر. / قائمة حاصد الأرواح. | The Grim Reaper's list (order of age). |
| `MAP7_S01.72` | Yes, the headcount is set / Young and old lined up / In order of age. | نعم، اكتمل العدد، / واصطف الصغار والكبار / بحسب أعمارهم. | as above |
| `MAP7_S01.73` | Then, the pathway opens / Awaiting them, the frenzied / Uproar, the feast of death! | عندها ينفتح الدرب، / وفي انتظارهم / صخب محموم، وليمة الموت! | as above |
| `MAP7_S02.130` | thou possess them / to guard thy spirit / evoke five rites / unveil thy fate | لتكن في حوزتك / فتحرس روحك / أقم الشعائر الخمس / واكشف عن مصيرك | The five ritual items. "Thou" is made formal Arabic. |
| `MAP3_S03.18` | Clouds flowing over a hill. | غيوم تنساب فوق تل. | Each line hints at a colour: white, blue, orange, green, violet, yellow, black, red. |
| `MAP3_S03.19` | Sky on a sunny day. | السماء في يوم مشمس. | as above |
| `MAP3_S03.20` | Tangerines that are bitter. | حبات يوسفي مُرّة. | as above |
| `MAP3_S03.21` | Lucky four-leaf-clover. | برسيمة الحظ رباعية الأوراق. | as above |
| `MAP3_S03.22` | Violets in the garden. | بنفسج في الحديقة. | as above |
| `MAP3_S03.23` | Dandelions along a path. | هندباء على جانب الدرب. | as above |
| `MAP3_S03.24` | Unavoidable sleeping time. | وقت النوم الذي لا مفر منه. | as above |
| `MAP3_S03.25` | Liquid flowing / from a slashed wrist. | سائل يتدفق / من معصم مجروح. | as above |

## 3. Ambiguous English

| Key | English | Arabic | Why to check |
|---|---|---|---|
| `MAP3_S06.22` | Strength must overcome / petty desire. / Childish sleep talk. | على القوة أن تقهر / الرغبات التافهة. / هذيان طفل نائم. | Dahlia's cryptic line, translated nearly word for word. |
| `MAP4_S04.38` | As young people moved away, / the people figured they'd been / summoned by the gods. | وحين كان الشبان يختفون، / ظن الناس أن الآلهة / هي التي استدعتهم. | "As young people moved away... summoned by the gods" was taken as people vanishing, which is what the next lines imply. |
| `MAP6_S01.17` | How did you get back here? | كيف وصلتِ إلى هنا؟ | Speaker order (Harry, Cybil, Cybil, Harry) was read from the context. |
| `MAP6_S01.18` | I followed the sewer. | سرت عبر المجاري. | as above |
| `MAP6_S01.19` | Were you the one / who cut the fence? | هل أنت من قطع السياج؟ | as above |
| `MAP6_S01.20` | Yeah. | نعم. | as above |
| `MAP6_S01.58` | To seal this town to the abyss, / the mark of Samael. | علامة سمائيل، / التي تختم مصير البلدة / في الهاوية. | "To seal this town to the abyss" is a fragment in English. |
| `MAP6_S01.85` | That creep's sure to show up / at the Amusement Park / pretty soon. | لا بد أن ذلك المخلوق سيظهر / في الملاهي / قريبًا. | "That creep" is taken as the demon, not Cybil or Dahlia. |
| `MAP6_S02.21` | Let me ask you, have you seen / a little girl around here? | لدي سؤال، هل مرت من هنا / طفلة صغيرة؟ | No name says who is being asked, so the wording has no gender. |
| `MAP6_S04.68` | Now you're half indebted / to this man for his help. | الفضل في هذا يعود جزئيًا / إلى مساعدة هذا الرجل. | "Now you're half indebted to this man" does not quite make sense in English; read as Dahlia crediting Harry. |
| `MAP7_S01.32` | Are there others? / It's pretty old... | هل هناك أعداد أخرى؟ / إنها قديمة جدًا... | "Others" read as other issues of the newspaper. |
| `MAP5_S02.36` | He came by. I handed over the / package that the woman left here. | جاء اليوم. سلمته الطرد / الذي تركته المرأة هنا. | The woman and the package: probably Dahlia or a courier, left open as in English. |
| `MAP2_S04.22` | Manufactured here? / Dealer * manufacturer? | هل يُصنع هنا؟ / التاجر * المصنّع؟ | A police memo; the asterisk is in the original. |
| `MAP7_S02.47` | Everything is going / according to plan. / Sheltered in the womb. | كل شيء يسير / وفق الخطة. / إنه في مأمن داخل الرحم. | "Sheltered in the womb": the subject (the god) is unstated in English and "he" here. |
| `MAP7_S02.54` | No, no. / These are just stalling tactics. | لا، لا. / هذا تعطيل مؤقت لا أكثر. | "Stalling tactics" said to reassure the others. |
| `MAP7_S02.60` | Feeling this child's pain, / it's sure to come. | حين يشعر بألم هذه الطفلة، / سيأتي حتمًا. | "It's sure to come": the other half of the soul. |
| `MAP7_S03.40` | He has been nurtured / by that nightmare. | وتغذّى هو / على ذلك الكابوس. | "He" is the god; Arabic keeps the same bare pronoun. |
| `MAP7_S03.77` | Give up! / That person no longer exists. | استسلم! / لم يعد لتلك الفتاة وجود. | "That person" is Cheryl, so الفتاة. |
| `MAP7_S01.62` | Go home. | عودي إلى بيتك. | Written on Alessa's school desk, so feminine. |
| `MAP7_S01.63` | Thief. | لصة. | as above |
| `MAP7_S01.64` | Drop dead. | موتي. | as above |
| `MAP7_S01.47` | Help me... | ساعدوني... | The nurse's diary: a plea to anyone, so plural. |

## 4. The damaged tape

The hospital tape is heard torn in the first half and whole near the end. The
fragments were cut from the full lines so that they match; check both together.

| Key | English | Arabic | Why to check |
|---|---|---|---|
| `MAP3_S03.29` | Still ===== unusua== / ====fever... | ما زالت ======= / ===== غريب... | |
| `MAP7_S02.34` | Still has an unusually / high fever... | ما زالت حرارتها مرتفعة / بشكل غريب... | as above |
| `MAP3_S03.30` | === don't ===== / get==== puls== | === لا ===== / === لها نبض== | |
| `MAP7_S02.35` | Eyes don't open... / getting a pulse... | لا تفتح عينيها... / لكن لها نبض... | as above |
| `MAP3_S03.31` | === just bare========= | ===بالكاد========= | |
| `MAP7_S02.36` | But just barely breathing. | وهي بالكاد تتنفس. | as above |
| `MAP3_S03.32` | === skin is ======== | === جلدها ======== | |
| `MAP7_S02.37` | Her skin is all charred! | جلدها متفحم بالكامل! | as above |
| `MAP3_S03.33` | Even when I ch=== / ======== | حتى عندما أ=== / ======== | |
| `MAP7_S02.38` | Even when I change / the bandages, | حتى عندما أبدّل / الضمادات، | as above |
| `MAP3_S03.34` | ===================== / ==zing thro=== | ===================== / == من جديد=== | |
| `MAP7_S02.39` | the blood and pus just start / oozing through! | يبدأ الدم والقيح / بالتسرب من جديد! | as above |
| `MAP3_S03.35` | Why= / ================ chil===== | لماذا= / ================ الطفلة==== | |
| `MAP7_S02.40` | Why... / What is keeping that child alive? | لماذا... / ما الذي يُبقي تلك الطفلة حية؟ | as above |
| `MAP3_S03.37` | ==won't tell ==== / ======= | ==لن أخبر ==== / ======= | |
| `MAP7_S02.42` | I won't tell a soul / ...promise. | لن أخبر أحدًا / ...أعدك. | as above |
| `MAP3_S03.38` | ==please... | ==أرجوك... | |
| `MAP7_S02.43` | So please... | لذا أرجوك... | as above |

## 5. Taste and conversions

| Key | English | Arabic | Why to check |
|---|---|---|---|
| `MAP7_S01.38` | WHITE CLAUDIA. /  / Perennial herb found near water. / Reaches height of 10 to 15 in. / Oblong leaves, white blossoms. | كلوديا البيضاء. /  / عشبة معمّرة تنمو قرب الماء. / طولها من 25 إلى 40 سم. / أوراقها مستطيلة وأزهارها بيضاء. | Inches to centimetres, rounded. |
| `ITEM_DESC.97` | 3' long steel pipe. / Long range but of limited use. | أنبوب فولاذي طوله 90 سم. / مداه طويل، لكن نفعه محدود. | 3 feet to 90 cm. |
| `MAP5_S02.42` | 3 loaves of bread. / 3 cartons of milk. / 2 dozen eggs. | 3 أرغفة خبز. / 3 علب حليب. / 24 بيضة. | "2 dozen eggs" as 24. |
| `MAP3_S01.34` | The phone's out. / Can't get a dial tone. | الهاتف معطل. / لا توجد حرارة في الخط. | "No dial tone" with the everyday expression حرارة. |
| `MAP0_S01.42` | Hmph. | همف. | "Humph" as همف. |
| `MAP5_S03.31` | Humph. | همف. | as above |
| `MAP0_S01.34` | Hmmm... | امم... | "Hmmm" as امم. |
| `MAP7_S03.46` | This is the day of reckoning. | هذا هو يوم الحساب. | Day of reckoning: يوم الحساب has a strong religious ring, which suits the cult. |
| `ITEM_DESC.0` | Supplies nutrition to / recover a small amount of / stamina. | يمد الجسم بالتغذية / ويعيد قدرًا يسيرًا من الطاقة. | "Stamina" as الطاقة; the item screens show it as health. |
| `ITEM_DESC.1` | Heals injury to provide / moderate stamina recovery. | تعالج الجروح / وتعيد قدرًا متوسطًا من الطاقة. | as above |
| `ITEM_DESC.2` | Relieve pain to recover / stamina to high. / Effect lasts for a while. | تسكّن الألم وتعيد / قدرًا كبيرًا من الطاقة. / يدوم مفعولها بعض الوقت. | as above |
| `MENU.--Use_OK--` | ==Use OK== | ==صالح== | Shown beside an item: can it be used here. |
| `MENU.--Use_OK?--` | ==Use OK?== | ==صالح؟== | as above |
| `MENU.--Use_NG--` | ==Use NG== | ==لا يصلح== | as above |
| `MENU.Nowhere` | Nowhere | اللامكان | The final area's name. |
| `MENU.Ambient_Occlusion` | Ambient Occlusion | الإطباق المحيطي | Graphics terms with no common Arabic name. |
| `MENU.Tone_Mapping` | Tone Mapping | تعيين درجات اللون | as above |
| `MENU.Dithering` | Dithering | تنقيط الألوان | as above |
| `MENU.Bilinear` | Bilinear | ثنائي الخطية | as above |
| `MENU.Aniso_8x` | Aniso 8x | تباين الخواص 8x | as above |
