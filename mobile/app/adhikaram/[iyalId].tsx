import { useEffect, useState } from "react";
import { useLocalSearchParams, router } from "expo-router";
import { Pressable, SafeAreaView, ScrollView, Text } from "react-native";
import { useSQLiteContext } from "expo-sqlite";

export default function AdhikaramScreen() {
  const { iyalId } = useLocalSearchParams<{ iyalId: string }>();
  const database = useSQLiteContext();
  const [adhikarams, setAdhikarams] = useState<Array<{ id: number; name_ta: string }>>([]);

  useEffect(() => {
    void database.getAllAsync<{ id: number; name_ta: string }>(
      "SELECT id, name_ta FROM adhikaram WHERE iyal_id = ? ORDER BY id",
      Number(iyalId),
    ).then(setAdhikarams);
  }, [database, iyalId]);

  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: "#fffaf0" }}>
      <Pressable onPress={() => router.back()} style={{ padding: 16 }}><Text>← பின்செல்</Text></Pressable>
      <ScrollView contentContainerStyle={{ padding: 20, gap: 12 }}>
        <Text style={{ fontSize: 26, fontWeight: "700" }}>அதிகாரங்கள்</Text>
        {adhikarams.map(item => (
          <Pressable key={item.id} onPress={() => router.push({ pathname: "/kurals/[adhikaramId]", params: { adhikaramId: String(item.id) } })}
            style={{ backgroundColor: "white", borderRadius: 12, padding: 18, borderWidth: 1, borderColor: "#ead6b7" }}>
            <Text style={{ fontSize: 18 }}>{item.name_ta}</Text>
          </Pressable>
        ))}
      </ScrollView>
    </SafeAreaView>
  );
}
