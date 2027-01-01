import { useState } from "react";
import { router } from "expo-router";
import { Pressable, SafeAreaView, ScrollView, Text, TextInput, View } from "react-native";
import { useSQLiteContext } from "expo-sqlite";
import { buildSearchQuery, cleanKuralText } from "../utils/catalog";

export default function SearchScreen() {
  const database = useSQLiteContext();
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<Array<{ number: number; text_ta: string; adhikaram_name: string }>>([]);
  const [searched, setSearched] = useState(false);

  async function runSearch() {
    const search = buildSearchQuery(query);
    const rows = await database.getAllAsync<{ number: number; text_ta: string; adhikaram_name: string }>(
      search.sql,
      ...search.params,
    );
    setResults(rows);
    setSearched(true);
  }

  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: "#f6f1e7" }}>
      <View style={{ height: 54, paddingHorizontal: 16, flexDirection: "row", alignItems: "center" }}>
        <Pressable onPress={() => router.back()} style={{ width: 42, height: 42, borderRadius: 21, backgroundColor: "#fff", alignItems: "center", justifyContent: "center" }}>
          <Text style={{ fontSize: 20, color: "#542c1c" }}>←</Text>
        </Pressable>
      </View>
      <ScrollView contentContainerStyle={{ paddingHorizontal: 20, paddingBottom: 32, gap: 14 }}>
        <Text style={{ fontSize: 30, fontWeight: "800", color: "#35251a" }}>குறள் தேடல்</Text>
        <View style={{ flexDirection: "row", backgroundColor: "#fff", borderRadius: 16, padding: 6, borderWidth: 1, borderColor: "#e7dcc8" }}>
          <TextInput value={query} onChangeText={setQuery} onSubmitEditing={runSearch} returnKeyType="search" placeholder="எண் அல்லது தமிழ் / ஆங்கில சொல்"
            style={{ flex: 1, paddingHorizontal: 12, paddingVertical: 12, fontSize: 16 }} />
          <Pressable onPress={runSearch} style={{ width: 48, borderRadius: 12, backgroundColor: "#542c1c", alignItems: "center", justifyContent: "center" }}>
            <Text style={{ color: "white", fontSize: 18 }}>⌕</Text>
          </Pressable>
        </View>
        {searched && results.length === 0 && <Text>பொருந்திய குறள் இல்லை.</Text>}
        {results.map(result => (
          <Pressable key={result.number} onPress={() => router.push({ pathname: "/kural/[number]", params: { number: String(result.number) } })}
            style={{ backgroundColor: "#fff", borderRadius: 18, padding: 18, borderWidth: 1, borderColor: "#e7dcc8", shadowColor: "#3d2b1d", shadowOpacity: 0.06, shadowRadius: 10, elevation: 2 }}>
            <Text style={{ color: "#b26a35", marginBottom: 8, fontWeight: "700" }}>குறள் {result.number}  •  {result.adhikaram_name}</Text>
            <Text style={{ fontSize: 18, lineHeight: 30, color: "#35251a" }}>{cleanKuralText(result.text_ta)}</Text>
          </Pressable>
        ))}
      </ScrollView>
    </SafeAreaView>
  );
}
