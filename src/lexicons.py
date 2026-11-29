"""Hand-built sentiment and emotion lexicons (no external downloads required)."""

POSITIVE = {
    "good","great","excellent","amazing","awesome","fantastic","love","loved","loves","perfect","best",
    "happy","wonderful","superb","brilliant","nice","fine","pleased","recommend","recommended","reliable",
    "fast","smooth","beautiful","impressive","worth","enjoy","enjoyed","comfortable","easy","helpful",
    "improved","improvement","success","successful","win","wins","growth","gain","gains","strong","record",
    "breakthrough","hope","hopeful","celebrate","celebrated","delighted","thrilled","favorite","solid",
    "gorgeous","outstanding","satisfied","stunning","praised","boost","benefit","benefits","positive",
}
NEGATIVE = {
    "bad","terrible","awful","horrible","worst","hate","hated","poor","disappointing","disappointed",
    "broken","useless","waste","slow","buggy","defective","refund","angry","annoying","annoyed","cheap",
    "fail","failed","failure","crash","crashed","crisis","loss","losses","decline","drop","dropped","fear",
    "fears","scandal","attack","attacks","killed","dead","death","threat","threatens","warns","warning",
    "disaster","protest","unhappy","sad","regret","overpriced","unreliable","faulty","damaged","worse",
    "layoffs","cuts","recession","collapse","violence","fraud","stress","stressful","negative","delay","delayed",
    "scam","rude","dirty","uncomfortable","leaks","stopped","died","never",
}
NEGATORS = {"not","no","never","n't","hardly","barely","cannot","without","isnt","wasnt","dont","doesnt","didnt","cant","wont"}
INTENSIFIERS = {"very":1.3,"really":1.3,"extremely":1.5,"absolutely":1.5,"totally":1.4,"so":1.2,"incredibly":1.5,"highly":1.3,
                "slightly":0.7,"somewhat":0.8,"kinda":0.8,"a_bit":0.8}

EMOTIONS = {
    "joy":      {"love","loved","happy","delighted","thrilled","celebrate","celebrated","enjoy","enjoyed","wonderful",
                 "amazing","awesome","fantastic","pleased","great","perfect","stunning","gorgeous","excellent","fun"},
    "trust":    {"reliable","recommend","recommended","solid","trust","safe","durable","dependable","honest","consistent",
                 "worth","stable","quality"},
    "anger":    {"angry","furious","hate","hated","rude","annoying","annoyed","outrage","scam","fraud","unacceptable",
                 "ridiculous","terrible","awful","worst","protest"},
    "sadness":  {"sad","unhappy","regret","disappointed","disappointing","loss","losses","died","death","dead","grief",
                 "mourn","decline","lonely","cry"},
    "fear":     {"fear","fears","threat","threatens","warns","warning","crisis","worried","panic","danger","dangerous",
                 "risk","attack","attacks","recession","collapse"},
    "disgust":  {"dirty","disgusting","gross","horrible","filthy","cheap","defective","faulty","damaged","broken","leaks"},
    "surprise": {"surprised","surprising","unexpected","shocking","shocked","suddenly","unbelievable","wow","astonishing",
                 "breakthrough","stunning"},
}
