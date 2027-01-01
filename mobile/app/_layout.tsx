import { Stack } from "expo-router";
import { SQLiteProvider } from "expo-sqlite";

export default function Layout() {
  return (
    <SQLiteProvider databaseName="thirukkural.db" assetSource={{ assetId: require("../assets/thirukkural.db") }}>
      <Stack screenOptions={{ headerShown: false }} />
    </SQLiteProvider>
  );
}
