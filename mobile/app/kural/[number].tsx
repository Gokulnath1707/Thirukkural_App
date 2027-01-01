import { useEffect, useState } from "react";
import { useLocalSearchParams, router } from "expo-router";
import { Pressable, SafeAreaView, ScrollView, Text, View } from "react-native";
import { useSQLiteContext } from "expo-sqlite";
import { cleanKuralText } from "../../utils/catalog";

export default function KuralDetailScreen() {
  const { number } = useLocalSearchParams<{ number: string }>();
  const database = useSQLiteContext();
  const [kural, setKural] = useState<{ number: number; text_ta: string; transliteration: string } | null>(null);
  const [saved, setSaved] = useState(false);

  useEffect(() => {
    void database.execAsync("CREATE TABLE IF NOT EXISTS bookmarks (kural_number INTEGER PRIMARY KEY)");
    void database.getFirstAsync<{ number: number; text_ta: string; transliteration: string }>(
      "SELECT number, text_ta, transliteration FROM kural WHERE number = ?",
      Number(number),
    ).then(setKural);
    void database.getFirstAsync<{ kural_number: number }>(
      "SELECT kural_number FROM bookmarks WHERE kural_number = ?",
      Number(number),
    ).then(result => setSaved(Boolean(result)));
  }, [database, number]);

  async function toggleBookmark() {
    const value = Number(number);
    if (saved) {
      await database.runAsync("DELETE FROM bookmarks WHERE kural_number = ?", value);
      setSaved(false);
    } else {
      await database.runAsync("INSERT OR IGNORE INTO bookmarks(kural_number) VALUES (?)", value);
      setSaved(true);
    }
  }

  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: "#f6f1e7" }}>
      <View style={{ height: 54, paddingHorizontal: 16, flexDirection: "row", alignItems: "center" }}>
        <Pressable onPress={() => router.back()} style={{ width: 42, height: 42, borderRadius: 21, backgroundColor: "#fff", alignItems: "center", justifyContent: "center" }}>
          <Text style={{ fontSize: 20, color: "#542c1c" }}>←</Text>
        </Pressable>
      </View>
      <ScrollView contentContainerStyle={{ paddingHorizontal: 20, paddingBottom: 32, gap: 14 }}>
        {kural && (
          <>
            <View style={{ backgroundColor: "#542c1c", borderRadius: 24, padding: 22 }}>
              <Text style={{ color: "#efc98a", fontSize: 14, fontWeight: "700", marginBottom: 10 }}>குறள் {kural.number}</Text>
              <Text style={{ fontSize: 26, lineHeight: 42, color: "#fff", fontWeight: "700" }}>{cleanKuralText(kural.text_ta)}</Text>
            </View>
            <View style={{ backgroundColor: "#fff", borderRadius: 18, padding: 16, borderWidth: 1, borderColor: "#e7dcc8" }}>
              <Text style={{ fontSize: 15, lineHeight: 24, color: "#5d4a3d" }}>{kural.transliteration}</Text>
            </View>
            <Pressable onPress={toggleBookmark} style={{ backgroundColor: saved ? "#d89b3c" : "#fff", borderWidth: 1, borderColor: "#d89b3c", padding: 15, borderRadius: 14 }}>
              <Text style={{ color: saved ? "#2d1b12" : "#542c1c", textAlign: "center", fontWeight: "800" }}>
                {saved ? "சேமித்ததை நீக்கு" : "சேமி"}
              </Text>
            </Pressable>
            <Pressable onPress={() => router.push({ pathname: "/alagiduthal", params: { kuralNumber: String(kural.number) } })}
              style={{ backgroundColor: "#d89b3c", padding: 14, borderRadius: 12 }}>
              <Text style={{ color: "#2d1b12", textAlign: "center", fontWeight: "700" }}>அலகிடுதல் மூலம் ஆராய்க (Analyse with Alagiduthal)</Text>
            </Pressable>
          </>
        )}
      </ScrollView>
    </SafeAreaView>
  );
}
