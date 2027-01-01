import { useEffect, useState } from "react";
import { useLocalSearchParams, router } from "expo-router";
import { Pressable, SafeAreaView, ScrollView, Text } from "react-native";
import { useSQLiteContext } from "expo-sqlite";
import { cleanKuralText } from "../../utils/catalog";

export default function KuralsScreen() {
  const { adhikaramId } = useLocalSearchParams<{ adhikaramId: string }>();
  const database = useSQLiteContext();
  const [kurals, setKurals] = useState<Array<{ number: number; text_ta: string }>>([]);

  useEffect(() => {
    void database.getAllAsync<{ number: number; text_ta: string }>(
      "SELECT number, text_ta FROM kural WHERE adhikaram_id = ? ORDER BY number",
      Number(adhikaramId),
    ).then(setKurals);
  }, [database, adhikaramId]);

  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: "#fffaf0" }}>
      <Pressable onPress={() => router.back()} style={{ padding: 16 }}><Text>← பின்செல்</Text></Pressable>
      <ScrollView contentContainerStyle={{ padding: 20, gap: 12 }}>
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
