import { StatusBar } from 'expo-status-bar';
import { useState } from 'react';
import { StyleSheet, Text, View, TouchableOpacity, ActivityIndicator, Alert } from 'react-native';

export default function App() {
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState('点击下方按钮开门');

  const openDoor = async () => {
    setLoading(true);
    setStatus('正在请求...');

    const url = "https://pabaspmj.szxhdz.com:18000/xhapp/service/iacs/info/house/host/commandByHouseHostId";
    
    // Query parameters
    const params = new URLSearchParams({
      'token': "eyJhbGciOiJIUzUxMiJ9.eyJhdXRob3JpdGllcyI6Ik5vIHBlcm1pc3Npb24iLCJzdWIiOiIxODc3NjY2NTc0MiIsImV4cCI6MTc1OTk1MTM3NH0.JSv1DI47OzC1G1lny1tbJQJxehwPKX0rhCbWURWE5JUJfSd9jwiNhyMny0j6169hWw8IDALiFBx_VtnHXCaI9Q"
    });

    const fullUrl = `${url}?${params.toString()}`;

    const payload = {
      "houseHostId": "9f82593d-5ed1-4b56-94e7-9c4a81ce99ab",
      "peopleId": "7a6bd8c6-f5c3-4f95-a7f5-c8596f92b5d0",
      "roleType": "0"
    };

    const headers = {
      'Host': "pabaspmj.szxhdz.com:18000",
      'Content-Type': "application/json",
      'xweb_xhr': "1",
      'token': "eyJhbGciOiJIUzUxMiJ9.eyJhdXRob3JpdGllcyI6Ik5vIHBlcm1pc3Npb24iLCJzdWIiOiIxODc3NjY2NTc0MiIsImV4cCI6MTc1OTk1MTM3NH0.JSv1DI47OzC1G1lny1tbJQJxehwPKX0rhCbWURWE5JUJfSd9jwiNhyMny0j6169hWw8IDALiFBx_VtnHXCaI9Q",
      'Sec-Fetch-Site': "cross-site",
      'Sec-Fetch-Mode': "cors",
      'Sec-Fetch-Dest': "empty",
      'Accept-Language': "zh-CN,zh;q=0.9"
    };

    try {
      const response = await fetch(fullUrl, {
        method: 'POST',
        headers: headers,
        body: JSON.stringify(payload)
      });

      const json = await response.json();
      console.log(json);

      if (json.message === "操作成功") {
        setStatus('开门成功！');
        Alert.alert("成功", "开门成功！");
      } else {
        setStatus(`失败: ${json.message}`);
        Alert.alert("失败", json.message || "未知错误");
      }
    } catch (error) {
      console.error(error);
      setStatus(`请求出错: ${error.message}`);
      Alert.alert("错误", "网络请求失败，请检查网络连接");
    } finally {
      setLoading(false);
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>一键开门</Text>
      
      <View style={styles.statusContainer}>
        <Text style={styles.statusText}>{status}</Text>
      </View>

      <TouchableOpacity 
        style={styles.button} 
        onPress={openDoor}
        disabled={loading}
      >
        {loading ? (
          <ActivityIndicator color="#fff" />
        ) : (
          <Text style={styles.buttonText}>开 门</Text>
        )}
      </TouchableOpacity>
      
      <StatusBar style="auto" />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f5f5f5',
    alignItems: 'center',
    justifyContent: 'center',
    padding: 20,
  },
  title: {
    fontSize: 32,
    fontWeight: 'bold',
    marginBottom: 50,
    color: '#333',
  },
  statusContainer: {
    marginBottom: 50,
    padding: 20,
    backgroundColor: '#fff',
    borderRadius: 10,
    width: '100%',
    alignItems: 'center',
    elevation: 2,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
  },
  statusText: {
    fontSize: 18,
    color: '#666',
    textAlign: 'center',
  },
  button: {
    backgroundColor: '#007AFF',
    paddingVertical: 15,
    paddingHorizontal: 60,
    borderRadius: 30,
    width: '80%',
    alignItems: 'center',
    elevation: 5,
  },
  buttonText: {
    color: '#fff',
    fontSize: 20,
    fontWeight: 'bold',
  },
});
