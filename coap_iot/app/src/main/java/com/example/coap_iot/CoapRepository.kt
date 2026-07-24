package com.example.coap_iot

import org.eclipse.californium.core.CoapClient
import org.eclipse.californium.core.CoapHandler
import org.eclipse.californium.core.CoapObserveRelation
import org.eclipse.californium.core.CoapResponse
import org.eclipse.californium.core.coap.MediaTypeRegistry
import java.util.concurrent.ExecutorService
import java.util.concurrent.Executors

/**
 * Camada de acesso CoAP usando Eclipse Californium.
 * Todas as chamadas de rede rodam em background.
 */
class CoapRepository {

    data class Result(
        val success: Boolean,
        val code: String,
        val payload: String
    )

    private val executor: ExecutorService = Executors.newCachedThreadPool()
    private var observeRelation: CoapObserveRelation? = null
    private var observeClient: CoapClient? = null

    fun baseUrl(host: String, port: Int = 5683): String {
        val clean = host.trim().removePrefix("coap://").trimEnd('/')
        return "coap://$clean:$port"
    }

    fun getAsync(uri: String, onDone: (Result) -> Unit) {
        executor.execute {
            try {
                val client = CoapClient(uri)
                client.setTimeout(5000L)
                val response = client.get()
                client.shutdown()
                onDone(toResult(response))
            } catch (e: Exception) {
                onDone(Result(false, "ERROR", e.message ?: "falha GET"))
            }
        }
    }

    fun postAsync(uri: String, body: String, onDone: (Result) -> Unit) {
        executor.execute {
            try {
                val client = CoapClient(uri)
                client.setTimeout(5000L)
                val response = client.post(body, MediaTypeRegistry.TEXT_PLAIN)
                client.shutdown()
                onDone(toResult(response))
            } catch (e: Exception) {
                onDone(Result(false, "ERROR", e.message ?: "falha POST"))
            }
        }
    }

    fun discoverAsync(host: String, onDone: (Result) -> Unit) {
        val uri = "${baseUrl(host)}/.well-known/core"
        getAsync(uri, onDone)
    }

    fun observe(
        uri: String,
        onUpdate: (Result) -> Unit,
        onError: (String) -> Unit
    ) {
        stopObserve()
        try {
            val client = CoapClient(uri)
            observeClient = client
            observeRelation = client.observe(object : CoapHandler {
                override fun onLoad(response: CoapResponse?) {
                    onUpdate(toResult(response))
                }

                override fun onError() {
                    onError("Observe falhou / conexão perdida")
                }
            })
        } catch (e: Exception) {
            onError(e.message ?: "erro ao iniciar Observe")
        }
    }

    fun stopObserve() {
        try {
            observeRelation?.proactiveCancel()
        } catch (_: Exception) {
        }
        observeRelation = null
        try {
            observeClient?.shutdown()
        } catch (_: Exception) {
        }
        observeClient = null
    }

    fun parseLinkFormat(payload: String): List<String> {
        // Ex.: </system/cpu>;title="CPU";rt="sensor.cpu";obs,</system/memory>;...
        val regex = Regex("<([^>]+)>")
        return regex.findAll(payload)
            .map { it.groupValues[1] }
            .filter { it != "/.well-known/core" }
            .distinct()
            .sorted()
            .toList()
    }

    private fun toResult(response: CoapResponse?): Result {
        if (response == null) {
            return Result(false, "NULL", "sem resposta")
        }
        return Result(
            success = response.isSuccess,
            code = response.code?.toString() ?: "?",
            payload = response.responseText ?: ""
        )
    }
}
