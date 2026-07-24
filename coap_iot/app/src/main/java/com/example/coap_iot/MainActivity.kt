package com.example.coap_iot

import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.recyclerview.widget.LinearLayoutManager
import com.example.coap_iot.databinding.ActivityMainBinding

class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding
    private val repo = CoapRepository()
    private val mainHandler = Handler(Looper.getMainLooper())
    private val adapter = ResourceAdapter { path -> getResource(path) }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        binding.recyclerResources.layoutManager = LinearLayoutManager(this)
        binding.recyclerResources.adapter = adapter

        binding.btnDiscover.setOnClickListener { discover() }
        binding.btnObserveCpu.setOnClickListener { observeCpu() }
        binding.btnStopObserve.setOnClickListener {
            repo.stopObserve()
            appendOutput("Observe CPU parado.")
        }
        binding.btnSendMessage.setOnClickListener { postActuator("/actuators/message") }
        binding.btnSendLog.setOnClickListener { postActuator("/actuators/log") }

        // Parte D — recursos extras do servidor
        binding.btnUptime.setOnClickListener { getResource("/system/uptime") }
        binding.btnTime.setOnClickListener { getResource("/system/time") }
        binding.btnHostname.setOnClickListener { getResource("/system/hostname") }
        binding.btnHumidity.setOnClickListener { getResource("/environment/random-humidity") }
        binding.btnLight.setOnClickListener { getResource("/environment/random-light") }
    }

    override fun onDestroy() {
        repo.stopObserve()
        super.onDestroy()
    }

    private fun hostOrNull(): String? {
        val host = binding.editServerIp.text?.toString()?.trim().orEmpty()
        if (host.isBlank()) {
            Toast.makeText(this, "Informe o IP do servidor CoAP", Toast.LENGTH_SHORT).show()
            return null
        }
        return host
    }

    private fun discover() {
        val host = hostOrNull() ?: return
        appendOutput("Descobrindo /.well-known/core em $host …")
        repo.discoverAsync(host) { result ->
            mainHandler.post {
                if (!result.success) {
                    appendOutput("Falha descoberta [${result.code}]: ${result.payload}")
                    return@post
                }
                val paths = repo.parseLinkFormat(result.payload)
                adapter.submit(paths)
                appendOutput("Recursos (${paths.size}):\n" + paths.joinToString("\n"))
            }
        }
    }

    private fun getResource(path: String) {
        val host = hostOrNull() ?: return
        val uri = repo.baseUrl(host) + path
        appendOutput("GET $uri …")
        repo.getAsync(uri) { result ->
            mainHandler.post {
                appendOutput("GET $path [${result.code}]\n${result.payload}")
            }
        }
    }

    private fun observeCpu() {
        val host = hostOrNull() ?: return
        val uri = repo.baseUrl(host) + "/system/cpu"
        appendOutput("Observe $uri …")
        repo.observe(
            uri = uri,
            onUpdate = { result ->
                mainHandler.post {
                    appendOutput("OBS /system/cpu [${result.code}]\n${result.payload}")
                }
            },
            onError = { msg ->
                mainHandler.post { appendOutput("Observe erro: $msg") }
            }
        )
    }

    private fun postActuator(path: String) {
        val host = hostOrNull() ?: return
        val text = binding.editActuatorText.text?.toString()?.trim().orEmpty()
        if (text.isBlank()) {
            Toast.makeText(this, "Digite uma mensagem", Toast.LENGTH_SHORT).show()
            return
        }
        val uri = repo.baseUrl(host) + path
        appendOutput("POST $uri …")
        repo.postAsync(uri, text) { result ->
            mainHandler.post {
                appendOutput("POST $path [${result.code}]\n${result.payload}")
            }
        }
    }

    private fun appendOutput(text: String) {
        val current = binding.textOutput.text?.toString().orEmpty()
        val next = if (current.isBlank()) text else "$text\n\n$current"
        binding.textOutput.text = next.take(8000)
    }
}
