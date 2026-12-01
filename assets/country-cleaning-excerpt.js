// Source excerpt: region-country deduplication and normalization
const seenPairs = new Set();
const countryPairs = [];
for (const row of sourceRows) {
  const region = normalize(row[2]);
  const code = normalize(row[3]).toUpperCase();
  const key = `${region}|${code}`;
  if (!region || !code || seenPairs.has(key)) continue;

  const legacy = legacyNames.get(code);
  const chinese = legacy?.chinese ?? sourceChineseByCode.get(code) ?? chineseNames.of(code);
  const english = legacy?.english ?? englishNames.of(code);
  if (!chinese || chinese === code) throw new Error(`Missing Chinese country name for ${code}`);
  if (!english || english === code) throw new Error(`Missing English country name for ${code}`);

  seenPairs.add(key);
  countryPairs.push({ region, chinese, english, code });
}

