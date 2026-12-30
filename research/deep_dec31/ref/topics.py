import re
I=re.I
BOR=re.compile(r"\bSCP|naruto|pok[eé]mon|gojo|saitama|one punch|sharingan|attack on titan|titan|goku|saiyan|dragon ?ball|jujutsu|one piece|minecraft|roblox|marvel|\bDC\b|batman|spider|sukuna|mahito|toji|rock lee|\bLee\b|backrooms|squid game|godzilla|kong\b|superman|homelander|invincible|omni|viltrum|demon slayer|luffy|zoro|urban legend|teke|kunekune|siren head|huggy|poppy|hogwarts|harry potter|wizarding|solo leveling|sung jin|hashira|quirk|my hero|deku|death note|hunter x|bleach|ichigo|akatsuki|uchiha|itachi|madara|kakashi|hokage|ben 10|omnitrix|avatar|bender|fnaf|freddy|gta|fortnite|among us|sonic|mario|zelda|disney|pixar|elsa|star wars|jedi|sith|thanos|hulk|iron man|wolverine|deadpool|venom|flash\b|captain america|thor\b|loki|transformers|jurassic|barbie|skibidi|granny|momo|slender|bloody mary|kuchisake|hachishaku|hanako|wendigo|skinwalker|bigfoot|mothman|chupacabra|banban|digital circus|pomni|kpop|k-pop|huntr|wednesday|stranger things|vecna|hunger games|percy jackson|twilight|shrek|spongebob|tom and jerry|peppa|bluey|john wick|mr\.? ?beast|ishowspeed|ronaldo|messi|tesla|elon|iphone|netflix|youtube|tiktok|google|amazon|mcdonald|nike|baki|yujiro|kengan|sakamoto|chainsaw|makima|denji|tokyo ghoul|ghoul|frieren|vinland|berserk|blue lock|haikyuu|genshin|undertale|creepypasta|jeff the killer|five nights|yokai|kaguya|kraken|medusa|zeus|poseidon|hades|percy|cthulhu|conjuring|annabelle|pennywise|chucky|alien vs|predator|xenomorph|terminator|matrix|lord of the rings|gandalf|game of thrones|power rangers|ultraman|kaiju|doraemon|shinchan|inazuma|beyblade|yu-?gi|digimon|elden|dark souls|skyrim|resident evil|the last of us|zenitsu|tanjiro|nezuko|muzan|akaza|rengoku|shinobi kocho|yoriichi|kokushibo|domain expansion|cursed (energy|technique)|six eyes|haki|devil fruit|sharingan|rinnegan|chakra|jinchuriki|kurama|nine[- ]tail",I)
FAM=r"(mom|mum|mother|dad|father|parents?|grand\w+|brother|sister|twin|uncle|aunt|family|step\w+)"
G={
"crush / popular girl / romance":r"crush|girlfriend|boyfriend|\bkiss|married|marry|yandere|coldest girl|meanest girl|popular girl|\bex\b|fell in love|prettiest",
"bully":r"\bbull(y|ies|ied)",
"school / teacher / class":r"school|teacher|\bclass|student|principal|exam|homework|college",
"family member is the hero (X is/was your mom...)":r"(was|were|is|are|became|had) (secretly )?(your|a|an) .{0,25}\b"+FAM+r"\b|your "+FAM+r"\b.{0,12} (was|were|is|are|became)\b",
"any family word":r"\b"+FAM+r"\b",
"raised by":r"raised by|grew up (with|in|by)|adopted by",
"reborn / baby":r"reborn|reincarnat|\bbaby\b|born (as|with|in)",
"secret trainer / trained you":r"(train(ed|ing|s)?) you|secretly.{0,12}train|you had no idea",
"infinite IQ / genius":r"\bIQ\b|genius|smartest",
"strong / training / weights / gravity":r"strong|train|weights|gravity|muscle|\bpunch",
"every time / every day grows":r"every (time|day|second|hour|night|morning|minute|year)|doubled",
"body change (size, weight, age)":r"\bsize|height|\btall|shrink|shrunk|shrank|turned into|\bgrew\b|heavier|\bbody|giant|tiny|\bage[ds]?\b|\baging|heartbeat|bones|blood",
"classic power (speed, fly, invisible, teleport)":r"fastest|\bspeed|\bfly\b|\bflying|invisib|teleport|superpower|telekin|x-ray",
"time (stop, rewind, loop)":r"(stop|pause|froze|freeze|rewind|control|slow)\w* time|time (stop|froze|loop|travel)|same day|loop\b|go back in time|\brewind",
"mind reading / see things others can't":r"read (minds|thoughts|people)|hear (thoughts|everyone|people)|see (the future|how|when|people|everyone|death|ghost|numbers)|predict",
"immortal / can't die / death":r"immortal|\bdie[ds]?\b|\bdeath|unkill|invulnerab|liv(e|ed) forever",
"money / rich / poor / job":r"billion|million|money|\brich|\bboss|\bjob\b|\bbroke\b|\bpoor|\$|ceo",
"animals / language":r"animal|language|\bdog|\bcat\b|\bwolf|wolves|\blion|\bshark|\bbear\b",
"prison / war / survival / island":r"prison|\bwar\b|soldier|army|island|stranded|surviv|zombie|apocalyp|assassin",
"fantasy, no brand (dragon, demon, god, king, magic)":r"dragon|demon|\bgods?\b|\bking|prince|magic|vampire|angel|devil|villain|hero\b|monster|witch",
"last / only / everyone vanished":r"last (human|person|man|woman|girl|boy)|only (human|person|man|woman|boy|girl|one)|everyone (disappear|vanish|forgot|else)|no ?one|nobody",
"weak / pretended / underestimated":r"weak|pretend|hid(ing|e|den)?\b|secretly|loser|worst|rank(ed)? (zero|f|e|last|0)|underestimat",
"never / couldn't rule":r"\bnever\b|couldn'?t|can'?t|unable|only when|but only",
"perfect skill / luck / copy":r"perfect|never miss|\bluck|copy|master(ed)?\b|instantly|talent|reflex",
"history / ancient / medieval":r"ancient|medieval|roman|knight|samurai|ninja|egypt|viking|\b1[0-9]{3}\b(?! years)",
"science / earth / space":r"\bearth|\bsun\b|\bmoon|planet|space|ocean|oxygen|black hole|\bmars\b|gravity",
"gender swap / turned girl/boy":r"(become|became|turned|woke up|reborn|born).{0,20}\b(girl|boy|woman)\b|gender",
"sleep / hours compilation":r"\bsleep|\bhours?\b.*(what if|stor|video)|compilation|marathon",
}
G={g:re.compile(p,I) for g,p in G.items()}
BOR=re.compile(BOR.pattern+r"|draco|malfoy|hermione|snape|voldemort|weasley|\bharry\b|mahoraga|satan|jesus|lucifer|grim reaper|hat man|harionago|kankandara|manananggal|onna\b|\boni\b|ohaguro|ao-andon|horseman|joker|doctor doom|dr\.? doom|plane ?eater|train ?eater|\w+eater\b|siren ?head|dimitrescu|athena|sphinx|folklore|mytholog|japanese (ghost|monster|spirit)|WWE|chatgpt|\bsite\b|werewol|vampire|zombie|kitsune|yuki|bogeyman|boogeyman|krampus|santa|dracula|frankenstein|hercules|\bthor\b|odin|anubis|hachi|plankton|gumball|adventure time|rick and morty|simpsons|family guy|star butterfly|miraculous|ladybug|bakugo|todoroki|gyro|jojo|dio\b|stand user|kira\b|\bL\b.{0,6}death|nen\b|killua|hisoka|levi\b|eren|garou|genos|blast\b|cosmic garou|vegeta|gohan|broly|frieza|beerus|whis\b|geto\b|yuji|megumi|toji|maki\b|yuta|tung tung|brainrot|labubu|roblox|slenderman|entity|headless|ronaldo|taylor swift|trump|putin|hitler|einstein",I)
FAMH=lambda t:bool(G["family member is the hero (X is/was your mom...)"].search(t))
