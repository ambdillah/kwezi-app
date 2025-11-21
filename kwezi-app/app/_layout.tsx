import { Stack } from 'expo-router';
import { StatusBar } from 'expo-status-bar';
import { UserProvider } from '../contexts/UserContext';
import { useEffect } from 'react';
import { Platform, LogBox } from 'react-native';

export default function RootLayout() {
  useEffect(() => {
    // Masquer les avertissements spécifiques de react-native-web sur le web
    if (Platform.OS === 'web') {
      const originalError = console.error;
      console.error = (...args) => {
        // Filtrer l'erreur "Unknown event handler property 'onStartShouldSetResponder'"
        if (
          typeof args[0] === 'string' &&
          args[0].includes('onStartShouldSetResponder')
        ) {
          return;
        }
        originalError(...args);
      };
    }

    // Ignorer l'avertissement dans LogBox
    LogBox.ignoreLogs([
      'Unknown event handler property',
      'onStartShouldSetResponder',
    ]);
  }, []);

  return (
    <UserProvider>
      <StatusBar style="dark" />
      <Stack screenOptions={{ headerShown: false }}>
        <Stack.Screen name="index" />
        <Stack.Screen name="learn" />
        <Stack.Screen name="games" />
        <Stack.Screen name="progress" />
        <Stack.Screen name="admin" />
        <Stack.Screen name="badges" />
        <Stack.Screen name="offline" />
        <Stack.Screen name="export" />
        <Stack.Screen name="shop" options={{ presentation: 'modal' }} />
      </Stack>
    </UserProvider>
  );
}