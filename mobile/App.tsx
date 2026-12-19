
import {
  StatusBar,
  StyleSheet,
  Text,
  View,
} from "react-native";

export default function App() {
  return (
    <View style={styles.container}>
      <StatusBar barStyle="light-content" />

      <View style={styles.header}>
        <Text style={styles.logo}>SignSpeak</Text>
        <Text style={styles.version}>PROJECT PROTOTYPE · 0.1.0</Text>
      </View>

      <View style={styles.intro}>
        <Text style={styles.title}>
          Communication without barriers.
        </Text>

        <Text style={styles.description}>
          Bridging Malayalam speech and Indian Sign Language
          through accessible AI technology.
        </Text>
      </View>

      <Text style={styles.sectionTitle}>
        Translation directions
      </Text>

      <View style={styles.card}>
        <Text style={styles.cardTitle}>
          Speech to Sign
        </Text>
        <Text style={styles.cardDescription}>
          Malayalam speech or text to ISL sign representations.
        </Text>
        <Text style={styles.status}>COMING SOON</Text>
      </View>

      <View style={styles.card}>
        <Text style={styles.cardTitle}>
          Sign to Speech
        </Text>
        <Text style={styles.cardDescription}>
          ISL gestures to Malayalam text and speech.
        </Text>
        <Text style={styles.status}>COMING SOON</Text>
      </View>

      <View style={styles.footer}>
        <Text style={styles.footerText}>
          Built with React Native and Expo
        </Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#0B1220",
    paddingHorizontal: 24,
    paddingTop: 64,
    paddingBottom: 28,
  },
  header: {
    marginBottom: 54,
  },
  logo: {
    color: "#FFFFFF",
    fontSize: 27,
    fontWeight: "800",
    letterSpacing: 0.5,
  },
  version: {
    color: "#8290A5",
    fontSize: 10,
    letterSpacing: 1.5,
    marginTop: 6,
  },
  intro: {
    marginBottom: 40,
  },
  title: {
    color: "#FFFFFF",
    fontSize: 32,
    fontWeight: "800",
    lineHeight: 40,
    marginBottom: 14,
  },
  description: {
    color: "#AAB5C5",
    fontSize: 15,
    lineHeight: 24,
  },
  sectionTitle: {
    color: "#FFFFFF",
    fontSize: 17,
    fontWeight: "700",
    marginBottom: 16,
  },
  card: {
    backgroundColor: "#172338",
    borderColor: "#293951",
    borderWidth: 1,
    borderRadius: 16,
    padding: 20,
    marginBottom: 14,
  },
  cardTitle: {
    color: "#FFFFFF",
    fontSize: 19,
    fontWeight: "700",
    marginBottom: 8,
  },
  cardDescription: {
    color: "#AAB5C5",
    fontSize: 14,
    lineHeight: 21,
  },
  status: {
    color: "#65D6B0",
    fontSize: 10,
    fontWeight: "700",
    letterSpacing: 1.2,
    marginTop: 18,
  },
  footer: {
    marginTop: "auto",
    alignItems: "center",
  },
  footerText: {
    color: "#718096",
    fontSize: 12,
  },
});
