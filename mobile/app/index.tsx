import { useEffect, useState } from "react";
import { Pressable, SafeAreaView, ScrollView, Text, View } from "react-native";
import { useSQLiteContext } from "expo-sqlite";
import { router } from "expo-router";
import { cleanKuralText } from "../utils/catalog";

export default function HomeScreen() {
  const [paals, setPaals] = useState<Array<{ id: number; name_ta: string }>>([]);
  const [daily, setDaily] = useState<{ number: number; text_ta: string } | null>(null);
  const database = useSQLiteContext();

  useEffect(() => {
    void database.execAsync("CREATE TABLE IF NOT EXISTS bookmarks (kural_number INTEGER PRIMARY KEY)");
    void database.getAllAsync<{ id: number; name_ta: string }>(
      "SELECT id, name_ta FROM paal ORDER BY id",
    ).then(setPaals);
    const dayIndex = Math.floor(Date.now() / 86400000) % 1330 + 1;
    void database.getFirstAsync<{ number: number; text_ta: string }>(
      "SELECT number, text_ta FROM kural WHERE number = ?",
      dayIndex,
    ).then(result => setDaily(result ?? null));
  }, [database]);

  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: "#f6f1e7" }}>
      <ScrollView contentContainerStyle={{ paddingHorizontal: 20, paddingTop: 12, paddingBottom: 32, gap: 14 }}>
        <View style={{ flexDirection: "row", alignItems: "center", justifyContent: "space-between", marginBottom: 4 }}>
          <View>
            <Text style={{ fontSize: 13, color: "#b26a35", fontWeight: "700" }}>வள்ளுவர் தந்த வாழ்வியல்</Text>
            <Text style={{ fontSize: 34, fontWeight: "800", color: "#35251a" }}>திருக்குறள்</Text>
          </View>
        </View>
        <View style={{ flexDirection: "row", gap: 12 }}>
          <Pressable onPress={() => router.push("/search")} style={{ flex: 1, backgroundColor: "#542c1c", padding: 16, borderRadius: 16 }}>
            <Text style={{ color: "white", textAlign: "center", fontWeight: "800" }}>⌕  தேடல்</Text>
          </Pressable>
          <Pressable onPress={() => router.push("/bookmarks")} style={{ flex: 1, backgroundColor: "#fff", borderWidth: 1, borderColor: "#e0d4bc", padding: 16, borderRadius: 16 }}>
            <Text style={{ color: "#542c1c", textAlign: "center", fontWeight: "800" }}>♡  சேமித்தவை</Text>
          </Pressable>
        </View>
        <Pressable onPress={() => router.push("/alagiduthal")} style={{ backgroundColor: "#d89b3c", padding: 16, borderRadius: 16 }}>
          <Text style={{ color: "#35251a", textAlign: "center", fontWeight: "800" }}>அலகிடுதல் ஆய்வு</Text>
        </Pressable>
        {daily && (
          <Pressable onPress={() => router.push({ pathname: "/kural/[number]", params: { number: String(daily.number) } })}
            style={{ backgroundColor: "#fff", borderRadius: 16, padding: 16, borderWidth: 1, borderColor: "#ead6b7" }}>
            <Text style={{ color: "#8a5a32", marginBottom: 8 }}>இன்றைய குறள் • {daily.number}</Text>
            <Text style={{ fontSize: 20, lineHeight: 32 }}>{cleanKuralText(daily.text_ta)}</Text>
          </Pressable>
        )}
        <Text style={{ fontSize: 20, fontWeight: "700", marginTop: 8 }}>பால்</Text>
        {paals.map(paal => (
          <Pressable key={paal.id} onPress={() => router.push({ pathname: "/iyal/[paalId]", params: { paalId: String(paal.id) } })}
            style={{ backgroundColor: "white", borderRadius: 12, padding: 18, borderWidth: 1, borderColor: "#ead6b7" }}>
            <Text style={{ fontSize: 18 }}>{paal.name_ta}</Text>
          </Pressable>
        ))}
      </ScrollView>
    </SafeAreaView>
  );
}
