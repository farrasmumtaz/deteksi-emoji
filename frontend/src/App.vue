<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const message = ref('Loading...')

onMounted(async () => {
  try {
    const response = await axios.get(
      'http://127.0.0.1:8000/api/test'
    )

    message.value = response.data.message
  } catch (error) {
    console.error(error)
    message.value = 'Failed connect backend'
  }
})
</script>

<template>
  <div class="min-h-screen flex items-center justify-center bg-black text-white">
    <h1 class="text-4xl font-bold">
      {{ message }}
    </h1>
  </div>
</template>