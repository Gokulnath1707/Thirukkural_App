import { useEffect, useState } from "react";
import { router } from "expo-router";
import { Pressable, SafeAreaView, ScrollView, Text } from "react-native";
import { useSQLiteContext } from "expo-sqlite";
import { cleanKuralText } from "../utils/catalog";

export default function BookmarksScreen() {
  const database = useSQLiteContext();
  const [kurals, setKurals] = useState<Array<{ number: number; text_ta: string }>>([]);

  async function loadBookmarks() {
    await database.execAsync("CREATE TABLE IF NOT EXISTS bookmarks (kural_number INTEGER PRIMARY KEY)");
    const rows = await database.getAllAsync<{ number: number; text_ta: string }>(
      "SELECT k.number, k.text_ta FROM bookmarks b JOIN kural k ON k.number = b.kural_number ORDER BY k.number",
    );
    setKurals(rows);
  }

  useEffect(() => { void loadBookmarks(); }, [database]);

  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: "#fffaf0" }}>
      <Pressable onPress={() => router.back()} style={{ padding: 16 }}><Text>← பின்செல்</Text></Pressable>
      <ScrollView contentContainerStyle={{ padding: 20, gap: 12 }}>
        <Text style={{ fontSize: 26, fontWeight: "700" }}>சேமித்த குறள்கள்</Text>
        {kurals.length === 0 && <Text>இன்னும் குறள்கள் சேமிக்கப்படவில்லை.</Text>}
        {kurals.map(kural => (
          <Pressable key={kural.number} onPress={() => router.push({ pathname: "/kural/[number]", params: { number: String(kural.number) } })}
            style={{ backgroundColor: "white", borderRadius: 12, padding: 16, borderWidth: 1, borderColor: "#ead6b7" }}>
            <Text style={{ color: "#8a5a32", marginBottom: 6 }}>{kural.number}</Text>
            <Text style={{ fontSize: 17, lineHeight: 28 }}>{cleanKuralText(kural.text_ta)}</Text>
          </Pressable>
        ))}
      </ScrollView>
    </SafeAreaView>
  );
}
