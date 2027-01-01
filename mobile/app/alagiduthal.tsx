import { useEffect, useState } from "react";
import { router, useLocalSearchParams } from "expo-router";
import { Pressable, SafeAreaView, ScrollView, Text, TextInput, View } from "react-native";
import { useSQLiteContext } from "expo-sqlite";
import { buildSearchQuery, cleanKuralText } from "../utils/catalog";

type Rule = { name: string; pass: boolean; reason: string };
type Seer = { text: string; asai_pattern: string[]; vaipaadu: string | null };
type Line = { text: string; seer: Seer[] };
type Analysis = { valid: boolean; text: string; lines: Line[]; rules: Rule[]; warnings: string[] };
type KuralSearchResult = { number: number; text_ta: string; adhikaram_name: string };


export default function AlagiduthalScreen() {
  const { kuralNumber } = useLocalSearchParams<{ kuralNumber?: string }>();
  const database = useSQLiteContext();

  const [text, setText] = useState("");
  const [result, setResult] = useState<Analysis | null>(null);
  const [status, setStatus] = useState<"idle" | "waking" | "error" | "done">("idle");

  const [query, setQuery] = useState("");
  const [searchResults, setSearchResults] = useState<KuralSearchResult[]>([]);
  const [searched, setSearched] = useState(false);

  async function analyzeText(kuralText: string) {
    if (!kuralText.trim()) return;
    setStatus("waking");
    setResult(null);
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 30000);
    try {
      const apiUrl = process.env.EXPO_PUBLIC_ALAGIDUTHAL_URL || "http://192.168.0.115:8001/alagiduthal";
      const response = await fetch(apiUrl, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ kural_text: kuralText }),
        signal: controller.signal,
      });
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      setResult(await response.json() as Analysis);
      setStatus("done");
    } catch {
      setStatus("error");
    } finally {
      clearTimeout(timeout);
    }
  }

  useEffect(() => {
    if (kuralNumber) {
      void database.getFirstAsync<{ text_ta: string }>(
        "SELECT text_ta FROM kural WHERE number = ?",
        Number(kuralNumber),
      ).then(row => {
        if (row && row.text_ta) {
          const cleaned = cleanKuralText(row.text_ta);
          setText(cleaned);
          void analyzeText(cleaned);
        }
      });
    }
  }, [database, kuralNumber]);

  async function runSearch() {
    const search = buildSearchQuery(query);
    const rows = await database.getAllAsync<KuralSearchResult>(
      search.sql,
      ...search.params,
    );
    setSearchResults(rows);
    setSearched(true);
  }

  function selectKural(kuralText: string) {
    const cleaned = cleanKuralText(kuralText);
    setText(cleaned);
    setSearchResults([]);
    setSearched(false);
    setQuery("");
    void analyzeText(cleaned);
  }

  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: "#f6f1e7" }}>
      <View style={{ height: 54, paddingHorizontal: 16, flexDirection: "row", alignItems: "center" }}>
        <Pressable onPress={() => router.back()} style={{ width: 42, height: 42, borderRadius: 21, backgroundColor: "#fff", alignItems: "center", justifyContent: "center" }}>
          <Text style={{ fontSize: 20, color: "#542c1c" }}>←</Text>
        </Pressable>
      </View>
      <ScrollView contentContainerStyle={{ paddingHorizontal: 20, paddingBottom: 32, gap: 14 }}>
        <Text style={{ fontSize: 30, fontWeight: "800", color: "#35251a" }}>அலகிடுதல்</Text>

        <View style={{ backgroundColor: "#fff", borderWidth: 1, borderColor: "#e7dcc8", borderRadius: 18, padding: 14, gap: 10 }}>
          <Text style={{ fontWeight: "800", color: "#542c1c" }}>குறள் தேர்வு / தேடல்</Text>
          <View style={{ flexDirection: "row", backgroundColor: "#f6f1e7", borderRadius: 12, padding: 4 }}>
            <TextInput value={query} onChangeText={setQuery} onSubmitEditing={runSearch} placeholder="எண் அல்லது சொல்"
              style={{ flex: 1, paddingHorizontal: 10, paddingVertical: 10, fontSize: 16 }} />
            <Pressable onPress={runSearch} style={{ width: 44, borderRadius: 10, backgroundColor: "#542c1c", alignItems: "center", justifyContent: "center" }}>
              <Text style={{ color: "white", fontSize: 16 }}>⌕</Text>
            </Pressable>
          </View>
          {searched && searchResults.length === 0 && <Text>பொருந்திய குறள் இல்லை.</Text>}
          {searchResults.map(item => (
            <Pressable key={item.number} onPress={() => selectKural(item.text_ta)}
              style={{ backgroundColor: "#fffaf0", borderRadius: 8, padding: 10, borderWidth: 1, borderColor: "#ead6b7" }}>
              <Text style={{ color: "#8a5a32", fontSize: 12, marginBottom: 4 }}>{item.number} • {item.adhikaram_name}</Text>
              <Text numberOfLines={2} style={{ fontSize: 14 }}>{cleanKuralText(item.text_ta)}</Text>
            </Pressable>
          ))}
        </View>

        <TextInput value={text} onChangeText={setText} multiline placeholder="அல்லது இரு வரிக் குறளை நேரடியாக உள்ளிடவும்"
          style={{ minHeight: 90, backgroundColor: "white", borderWidth: 1, borderColor: "#ead6b7", borderRadius: 12, padding: 14, textAlignVertical: "top" }} />
        <Pressable onPress={() => analyzeText(text)} style={{ backgroundColor: "#542c1c", borderRadius: 12, padding: 14 }}>
          <Text style={{ color: "white", textAlign: "center", fontWeight: "700" }}>பகுப்பாய்வு</Text>
        </Pressable>
        {status === "waking" && <Text>சேவை எழுந்து வருகிறது. சற்று நேரம் காத்திருக்கவும்…</Text>}
        {status === "error" && (
          <>
            <Text>சேவையை அணுக முடியவில்லை. இணையத்தையும் மீண்டும் முயற்சி செய்யவும்.</Text>
            <Pressable onPress={() => analyzeText(text)} style={{ backgroundColor: "#d89b3c", borderRadius: 12, padding: 12 }}>
              <Text style={{ textAlign: "center", fontWeight: "700" }}>மீண்டும் முயலவும்</Text>
            </Pressable>
          </>
        )}
        {result && (
          <>
            <Text style={{ fontSize: 18, fontWeight: "700", color: result.valid ? "#2f6b3b" : "#9a2d20" }}>
              {result.valid ? "சரி" : "பிழை உள்ளது"}
            </Text>
            {result.lines.map((line, lineIndex) => (
              <Text key={lineIndex} style={{ fontSize: 18, lineHeight: 30 }}>{line.text}</Text>
            ))}
            {result.rules.map((rule, index) => (
              <Text key={index} style={{ color: rule.pass ? "#2f6b3b" : "#9a2d20" }}>
                {rule.pass ? "✓" : "✗"} {rule.name}: {rule.reason}
              </Text>
            ))}
          </>
        )}
      </ScrollView>
    </SafeAreaView>
  );
}
