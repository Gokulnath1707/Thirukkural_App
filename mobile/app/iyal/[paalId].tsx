import { useEffect, useState } from "react";
import { useLocalSearchParams, router } from "expo-router";
import { Pressable, SafeAreaView, ScrollView, Text } from "react-native";
import { useSQLiteContext } from "expo-sqlite";

export default function IyalScreen() {
  const { paalId } = useLocalSearchParams<{ paalId: string }>();
  const database = useSQLiteContext();
  const [iyals, setIyals] = useState<Array<{ id: number; name_ta: string }>>([]);

  useEffect(() => {
    void database.getAllAsync<{ id: number; name_ta: string }>(
      "SELECT id, name_ta FROM iyal WHERE paal_id = ? ORDER BY id",
      Number(paalId),
    ).then(setIyals);
  }, [database, paalId]);

  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: "#fffaf0" }}>
      <Pressable onPress={() => router.back()} style={{ padding: 16 }}><Text>← பின்செல்</Text></Pressable>
      <ScrollView contentContainerStyle={{ padding: 20, gap: 12 }}>
        <Text style={{ fontSize: 26, fontWeight: "700" }}>இயல்கள்</Text>
        {iyals.map(iyal => (
          <Pressable key={iyal.id} onPress={() => router.push({ pathname: "/adhikaram/[iyalId]", params: { iyalId: String(iyal.id) } })}
            style={{ backgroundColor: "white", borderRadius: 12, padding: 18, borderWidth: 1, borderColor: "#ead6b7" }}>
            <Text style={{ fontSize: 18 }}>{iyal.name_ta}</Text>
          </Pressable>
        ))}
      </ScrollView>
    </SafeAreaView>
  );
}
